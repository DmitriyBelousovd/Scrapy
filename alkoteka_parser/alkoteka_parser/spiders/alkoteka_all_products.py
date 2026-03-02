import json
import scrapy
import time
from urllib.parse import urlencode

from ..constants import (
    CITY_UUID,
    CATEGORY_COOKIES,
    CATEGORY_HEADERS,
)


class AlkotekaAllProductsSpider(scrapy.Spider):
    name = "alkoteka_all_products"

    city_uuid = CITY_UUID
    per_page = 5000

    cookies = CATEGORY_COOKIES
    headers = CATEGORY_HEADERS

    def __init__(self, category_slug='krepkiy-alkogol', *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.category_slug = category_slug

    def start_requests(self):
        params = {
            'city_uuid': self.city_uuid,
            'page': '1',
            'per_page': str(self.per_page),
            'root_category_slug': self.category_slug,
        }

        url = f"https://alkoteka.com/web-api/v1/product?{urlencode(params)}"

        self.logger.info(f"Сбор товаров из категории: {self.category_slug}")
        yield scrapy.Request(
            url=url,
            cookies=self.cookies,
            headers=self.headers,
            callback=self.parse,
            meta={'page': 1}
        )

    def parse(self, response):
        data = json.loads(response.text)
        products = data.get('results', [])
        current_page = response.meta['page']

        self.logger.info(f"Страница {current_page}: {len(products)} товаров")

        # ТОЛЬКО базовые поля, БЕЗ детальных запросов
        for product in products:
            yield {
                'uuid': product.get('uuid'),
                'vendor_code': product.get('vendor_code'),
                'name': product.get('name'),
                'slug': product.get('slug'),
                'category_slug': product.get('category_slug'),
                'price': product.get('price'),
                'prev_price': product.get('prev_price'),
                'quantity_total': product.get('quantity_total'),
                'image_url': product.get('image_url'),
                'available': product.get('available'),
                'new': product.get('new'),
                'recomended': product.get('recomended'),
                'action_labels': product.get('action_labels'),
                'filter_labels': product.get('filter_labels'),
            }

        # Пагинация
        if products:
            next_page = current_page + 1
            params = {
                'city_uuid': self.city_uuid,
                'page': str(next_page),
                'per_page': str(self.per_page),
                'root_category_slug': self.category_slug,
            }
            next_url = f"https://alkoteka.com/web-api/v1/product?{urlencode(params)}"

            yield scrapy.Request(
                url=next_url,
                cookies=self.cookies,
                headers=self.headers,
                callback=self.parse,
                meta={'page': next_page}
            )
            time.sleep(0.5)

    def errback(self, failure):
        """Обработка ошибок"""
        self.logger.error(f"Ошибка при запросе: {failure.request.url}")