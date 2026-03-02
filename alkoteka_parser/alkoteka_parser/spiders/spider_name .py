import json
import os
import scrapy
import time
from urllib.parse import urlencode

from ..constants import (
    ALLOWED_DOMAINS,
    CITY_UUID,
    START_URLS,
    CATEGORY_COOKIES,
    CATEGORY_HEADERS,
    PRODUCT_COOKIES,
    PRODUCT_HEADERS,
)


class AlkotekaApiSpider(scrapy.Spider):
    name = "spider_name"
    allowed_domains = ALLOWED_DOMAINS
    city_uuid = CITY_UUID
    processed_count = 0
    products_per_category = 100
    max_categories = 3

    def __init__(self, urls_file=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if urls_file:
            file_path = os.path.abspath(urls_file)
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    self.start_urls = [
                        line.strip() for line in f if line.strip()
                    ]
                self.logger.info(
                    f"Загружено {len(self.start_urls)} "
                    f"ссылок из файла: {file_path}"
                )
            except FileNotFoundError:
                self.logger.error(f"Файл не найден: {file_path}")
                self.start_urls = START_URLS
        else:
            self.logger.info("Используются ссылки по умолчанию.")
            self.start_urls = START_URLS

    def errback(self, failure):
        self.logger.error(f'Ошибка при обработке запроса: {failure.request.url}')
        if failure.check(scrapy.exceptions.TimeoutError):
            self.logger.warning('Таймаут при запросе')
        elif failure.check(scrapy.exceptions.TCPTimedOutError):
            self.logger.warning('Таймаут TCP соединения')
        else:
            self.logger.warning(f'Другая ошибка: {failure.getTraceback()}')

    def closed(self, reason):
        self.logger.info(f"Парсер завершил работу. Причина: {reason}")
        self.logger.info(f"Всего обработано товаров: {self.processed_count}")

    def start_requests(self):
        categories_to_process = self.start_urls[:self.max_categories]

        for url in categories_to_process:
            category_slug = url.split('/catalog/')[-1].strip('/')

            params = {
                'city_uuid': self.city_uuid,
                'page': '1',
                'per_page': str(self.products_per_category),
                'root_category_slug': category_slug,
            }

            url_with_params = f"https://alkoteka.com/web-api/v1/product?{urlencode(params)}"

            self.logger.info(f"Начинаем сбор категории: {category_slug}")
            self.logger.info(f"URL категории: {url_with_params}")

            yield scrapy.Request(
                url=url_with_params,
                cookies=CATEGORY_COOKIES,
                headers=CATEGORY_HEADERS,
                callback=self.parse_category,
                meta={
                    'category_slug': category_slug,
                    'category_url': url,
                    'page': 1,
                    'category_products_count': 0
                },
                errback=self.errback
            )

            time.sleep(1)

    def parse_category(self, response):
        try:
            data = json.loads(response.text)
        except json.JSONDecodeError as e:
            self.logger.error(f"Ошибка декодирования JSON: {e}")
            return

        products = data.get('results', [])
        category_slug = response.meta['category_slug']
        category_url = response.meta['category_url']
        current_page = response.meta['page']
        category_products_count = response.meta.get('category_products_count', 0)

        self.logger.info(f"Категория {category_slug}, страница {current_page}: получено {len(products)} товаров")

        for product in products:
            product_slug = product.get('slug')

            if product_slug:
                params = {'city_uuid': self.city_uuid}
                product_api_url = f"https://alkoteka.com/web-api/v1/product/{product_slug}?{urlencode(params)}"

                self.logger.info(f"Детальный запрос для товара {product_slug}")
                self.logger.info(f"URL детального запроса: {product_api_url}")

                yield scrapy.Request(
                    url=product_api_url,
                    cookies=PRODUCT_COOKIES,
                    headers=PRODUCT_HEADERS,
                    callback=self.parse_product_detail,
                    meta={
                        'basic_product': product,
                        'category_url': category_url,
                        'category_slug': category_slug
                    },
                    errback=self.errback,
                    priority=10
                )

                category_products_count += 1
                time.sleep(0.2)

        if products and category_products_count < self.products_per_category:
            next_page = current_page + 1

            params = {
                'city_uuid': self.city_uuid,
                'page': str(next_page),
                'per_page': str(self.products_per_category),
                'root_category_slug': category_slug,
            }

            next_url = f"https://alkoteka.com/web-api/v1/product?{urlencode(params)}"

            yield scrapy.Request(
                url=next_url,
                cookies=CATEGORY_COOKIES,
                headers=CATEGORY_HEADERS,
                callback=self.parse_category,
                meta={
                    'category_slug': category_slug,
                    'category_url': category_url,
                    'page': next_page,
                    'category_products_count': category_products_count
                },
                errback=self.errback
            )

            time.sleep(0.5)

    def parse_product_detail(self, response):
        try:
            product_data = json.loads(response.text)

            if 'results' in product_data:
                product_data = product_data['results']

        except json.JSONDecodeError as e:
            self.logger.error(f"Ошибка декодирования JSON детальной информации: {e}")
            self.logger.error(f"URL: {response.url}")
            self.logger.error(f"Статус: {response.status}")
            return

        basic_product = response.meta['basic_product']
        category_url = response.meta['category_url']

        combined_product = {**basic_product, **product_data}

        item = self.parse_product(combined_product, category_url)

        self.processed_count += 1
        if self.processed_count % 10 == 0:
            self.logger.info(f"Всего обработано товаров: {self.processed_count}")

        return item

    def parse_product(self, product, category_url):
        timestamp = int(time.time())

        rpc = str(product.get('vendor_code', ''))

        product_slug = product.get('slug', '')
        product_url = f"https://alkoteka.com/product/{product_slug}"

        title = product.get('name', '')

        filter_labels = product.get('filter_labels', [])
        for label in filter_labels:
            if label.get('filter') == 'obem' and label.get('title'):
                volume = label.get('title', '')
                if volume and volume not in title:
                    title = f"{title}, {volume}"

        marketing_tags = []

        action_labels = product.get('action_labels', [])
        for label in action_labels:
            if label.get('title'):
                marketing_tags.append(label.get('title'))

        if product.get('new'):
            marketing_tags.append('Новинка')
        if product.get('recomended'):
            marketing_tags.append('Рекомендуем')

        price_details = product.get('price_details', [])
        if price_details and not marketing_tags:
            marketing_tags.append('Скидка')

        brand = title.split()[0] if title else ''

        section = []
        category = product.get('category', {})
        if category:
            parent = category.get('parent')
            if parent and parent.get('name'):
                section.append(parent.get('name'))
            if category.get('name'):
                section.append(category.get('name'))

        current_price = product.get('price', 0)
        original_price = product.get('prev_price', current_price)

        try:
            current_price = float(current_price)
        except (TypeError, ValueError):
            current_price = 0.0

        try:
            original_price = float(original_price) if original_price else current_price
        except (TypeError, ValueError):
            original_price = current_price

        sale_tag = ""
        if original_price > current_price and original_price > 0:
            discount_percentage = int(round((original_price - current_price) / original_price * 100))
            sale_tag = f"Скидка {discount_percentage}%"

        available = product.get('available', False)
        quantity_total = product.get('quantity_total', 0)

        in_stock = available or quantity_total > 0
        count = quantity_total if quantity_total else 0

        main_image = product.get('image_url', '')
        if main_image:
            main_image = main_image.replace('/storage/', '/')

        set_images = [main_image] if main_image else []

        images = product.get('images', [])
        for img in images:
            img_url = img.get('url', '')
            if img_url and img_url not in set_images:
                img_url = img_url.replace('/storage/', '/')
                set_images.append(img_url)

        metadata = {}

        text_blocks = product.get('text_blocks', [])
        for block in text_blocks:
            if block.get('title') == 'Описание' and block.get('content'):
                metadata['__description'] = block.get('content')
                break

        if '__description' not in metadata and text_blocks:
            metadata['__description'] = text_blocks[0].get('content', '')

        for label in filter_labels:
            filter_type = label.get('filter', '')
            title_value = label.get('title', '')

            if filter_type == 'obem':
                metadata['Объем'] = title_value
            elif filter_type == 'krepost':
                metadata['Крепость'] = title_value
            elif filter_type == 'cvet':
                metadata['Цвет'] = title_value
            elif filter_type == 'soderzanie-saxara':
                metadata['Содержание сахара'] = title_value
            elif filter_type == 'strana':
                metadata['Страна'] = title_value
            elif filter_type == 'region':
                metadata['Регион'] = title_value
            elif filter_type == 'brend':
                metadata['Бренд'] = title_value
            elif filter_type == 'proizvoditel':
                metadata['Производитель'] = title_value
            elif filter_type == 'vid':
                metadata['Вид'] = title_value
            elif filter_type == 'sortovoi-sostav':
                metadata['Сортовой состав'] = title_value

        if product.get('vendor_code'):
            metadata['Артикул'] = str(product['vendor_code'])

        if product.get('uuid'):
            metadata['UUID'] = product['uuid']

        if product.get('subname'):
            metadata['Оригинальное название'] = product['subname']

        description_blocks = product.get('description_blocks', [])
        for block in description_blocks:
            if block.get('title') and block.get('values'):
                values = block.get('values', [])
                if values:
                    if block.get('type') == 'range':
                        min_val = block.get('min')
                        max_val = block.get('max')
                        if min_val == max_val:
                            metadata[block['title']] = f"{min_val}{block.get('unit', '')}"
                        else:
                            metadata[block['title']] = f"{min_val}-{max_val}{block.get('unit', '')}"
                    else:
                        metadata[block['title']] = values[0].get('name', '')

        variants_data = product.get('variants', [])
        variants = len(variants_data) if variants_data else 1

        item = {
            "timestamp": timestamp,
            "RPC": rpc,
            "url": product_url,
            "title": title,
            "marketing_tags": marketing_tags,
            "brand": brand,
            "section": section,
            "price_data": {
                "current": current_price,
                "original": original_price,
                "sale_tag": sale_tag,
            },
            "stock": {
                "in_stock": in_stock,
                "count": count,
            },
            "assets": {
                "main_image": main_image,
                "set_images": set_images,
                "view360": [],
                "video": [],
            },
            "metadata": metadata,
            "variants": variants,
        }

        return item