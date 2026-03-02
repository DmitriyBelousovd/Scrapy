# Парсер сайта Alkoteka

Scrapy-паук для сбора данных о товарах с сайта alkoteka.com.


 # Запуск парсера
1. Базовый запуск по API (Категории+подробное описание)
- scrapy crawl spider_name -O result.json


2. Запуск парсера для всей номенклатуры товара категории крепкий алкоголь по API
- scrapy crawl alkoteka_all_products -o  result.json


3. Парсинг по HTML
- scrapy crawl alkoteka_html -O result.json
