# مكتبة entsoe_py للغة APL

مكتبة entsoe للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `entsoe`.

## التثبيت

```
عمار مكتبة تحميل entsoe_py
```

أو من داخل مشروعك:

```apl
استورد entsoe
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `entsoe`، فلازم تكون متسطبة:

```
pip install entsoe-py
```

## الكلمات اللي بتضيفها

**127 عنصراً عربياً** (الدوال: 123، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينتسوي_بارسيرس_بارس_اجريجاتيد_بيدس` | `entsoe.parsers.parse_aggregated_bids` | دالة |
| `ينتسوي_بارسيرس_بارس_اكتيفاتيد_بالانسينج_ينيرجي_بريسيس` | `entsoe.parsers.parse_activated_balancing_energy_prices` | دالة |
| `ينتسوي_بارسيرس_بارس_بروكوريد_بالانسينج_كاباسيتي` | `entsoe.parsers.parse_procured_balancing_capacity` | دالة |
| `ينتسوي_بارسيرس_بارس_بروكوريد_بالانسينج_كاباسيتي_اضمم` | `entsoe.parsers.parse_procured_balancing_capacity_zip` | دالة |
| `ينتسوي_بارسيرس_بارس_بريسيس` | `entsoe.parsers.parse_prices` | دالة |
| `ينتسوي_بارسيرس_بارس_جينيراتيون` | `entsoe.parsers.parse_generation` | دالة |
| `ينتسوي_بارسيرس_بارس_كروسبوردير_فلوس` | `entsoe.parsers.parse_crossborder_flows` | دالة |
| `ينتسوي_بارسيرس_بارس_كونتراكتيد_ريسيرف` | `entsoe.parsers.parse_contracted_reserve` | دالة |
| `ينتسوي_بارسيرس_بارس_كونتراكتيد_ريسيرف_اضمم` | `entsoe.parsers.parse_contracted_reserve_zip` | دالة |
| `ينتسوي_بارسيرس_بارس_لودس` | `entsoe.parsers.parse_loads` | دالة |
| `ينتسوي_بارسيرس_بارس_نيتبوسيتيونس` | `entsoe.parsers.parse_netpositions` | دالة |
| `ينتسوي_بارسيرس_بارس_واتير_هيدرو` | `entsoe.parsers.parse_water_hydro` | دالة |
| `ينتسوي_بارسيرس_بارس_وفشور_ونافيلابيليتي` | `entsoe.parsers.parse_offshore_unavailability` | دالة |
| `ينتسوي_بارسيرس_بارس_ونافيلابيليتيس` | `entsoe.parsers.parse_unavailabilities` | دالة |
| `ينتسوي_بارسيرس_بارس_يمبالانك_بريسيس` | `entsoe.parsers.parse_imbalance_prices` | دالة |
| `ينتسوي_بارسيرس_بارس_يمبالانك_بريسيس_اضمم` | `entsoe.parsers.parse_imbalance_prices_zip` | دالة |
| `ينتسوي_بارسيرس_بارس_يمبالانك_فولوميس` | `entsoe.parsers.parse_imbalance_volumes` | دالة |
| `ينتسوي_بارسيرس_بارس_يمبالانك_فولوميس_اضمم` | `entsoe.parsers.parse_imbalance_volumes_zip` | دالة |
| `ينتسوي_بارسيرس_بارس_ينستاليد_كاباسيتي_بير_بلانت` | `entsoe.parsers.parse_installed_capacity_per_plant` | دالة |
| `ينتسوي_ديكوراتورس_إعادة_محاولة` | `entsoe.decorators.retry` | دالة |
| `ينتسوي_ديكوراتورس_باجيناتيد` | `entsoe.decorators.paginated` | دالة |
| `ينتسوي_ديكوراتورس_دوكومينتس_ليميتيد` | `entsoe.decorators.documents_limited` | دالة |
| `ينتسوي_ديكوراتورس_ديدوبليكات_دوكومينتس_ليميتيد` | `entsoe.decorators.deduplicate_documents_limited` | دالة |
| `ينتسوي_ديكوراتورس_سنة_ليميتيد` | `entsoe.decorators.year_limited` | دالة |
| `ينتسوي_ديكوراتورس_شهر_ليميتيد` | `entsoe.decorators.month_limited` | دالة |
| `ينتسوي_ديكوراتورس_يوم_ليميتيد` | `entsoe.decorators.day_limited` | دالة |
| `ينتسوي_فيليس_ديكوراتورس_تشيك_منتهي` | `entsoe.files.decorators.check_expired` | دالة |
| `ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت` | `entsoe.files.entsoe_files.EntsoeFileClient` | دالة |
| `ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_دونلود_سينجل_ملف` | `entsoe.files.entsoe_files.EntsoeFileClient.download_single_file` | دالة |
| `ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_دونلود_سينجل_ملف_راو` | `entsoe.files.entsoe_files.EntsoeFileClient.download_single_file_raw` | دالة |
| `ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_دونلود_مولتيبل_فيليس` | `entsoe.files.entsoe_files.EntsoeFileClient.download_multiple_files` | دالة |
| `ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_دونلود_مولتيبل_فيليس_راو` | `entsoe.files.entsoe_files.EntsoeFileClient.download_multiple_files_raw` | دالة |
| `ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_قائمة_فولدير` | `entsoe.files.entsoe_files.EntsoeFileClient.list_folder` | دالة |
| `ينتسوي_مابينجس_اري` | `entsoe.mappings.Area` | دالة |
| `ينتسوي_مابينجس_اري_يملك_كود` | `entsoe.mappings.Area.has_code` | دالة |
| `ينتسوي_مابينجس_لوكوب_اري` | `entsoe.mappings.lookup_area` | دالة |
| `ينتسوي_ميسك_بيرويس` | `entsoe.misc.pairwise` | دالة |
| `ينتسوي_ميسك_سنة_بلوكس` | `entsoe.misc.year_blocks` | دالة |
| `ينتسوي_ميسك_شهر_بلوكس` | `entsoe.misc.month_blocks` | دالة |
| `ينتسوي_ميسك_يوم_بلوكس` | `entsoe.misc.day_blocks` | دالة |
| `ينتسوي_وتيلس_تشيك_جديد_اري_كوديس` | `entsoe.utils.check_new_area_codes` | دالة |
| `ينتسوي_يكسيبتيونس_باجيناتيون_خطأ` | `entsoe.exceptions.PaginationError` | دالة |
| `ينتسوي_يكسيبتيونس_نو_ماتشينج_بيانات_خطأ` | `entsoe.exceptions.NoMatchingDataError` | دالة |
| `ينتسوي_يكسيبتيونس_ينفاليد_PSR_نوع_خطأ` | `entsoe.exceptions.InvalidPSRTypeError` | دالة |
| `ينتسوي_يكسيبتيونس_ينفاليد_باراميتير_خطأ` | `entsoe.exceptions.InvalidParameterError` | دالة |
| `ينتسوي_يكسيبتيونس_ينفاليد_بوسينيس_باراميتير_خطأ` | `entsoe.exceptions.InvalidBusinessParameterError` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت` | `entsoe.entsoe.EntsoePandasClient` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_اجريجات_واتير_ريسيرفويرس_اند_هيدرو_ستوراج` | `entsoe.entsoe.EntsoePandasClient.query_aggregate_water_reservoirs_and_hydro_storage` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_اجريجاتيد_بيدس` | `entsoe.entsoe.EntsoePandasClient.query_aggregated_bids` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_اكتيفاتيد_بالانسينج_ينيرجي` | `entsoe.entsoe.EntsoePandasClient.query_activated_balancing_energy` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_اكتيفاتيد_بالانسينج_ينيرجي_بريسيس` | `entsoe.entsoe.EntsoePandasClient.query_activated_balancing_energy_prices` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_بروكوريد_بالانسينج_كاباسيتي` | `entsoe.entsoe.EntsoePandasClient.query_procured_balancing_capacity` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_جينيراتيون` | `entsoe.entsoe.EntsoePandasClient.query_generation` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_جينيراتيون_بير_بلانت` | `entsoe.entsoe.EntsoePandasClient.query_generation_per_plant` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_جينيراتيون_فوريكاست` | `entsoe.entsoe.EntsoePandasClient.query_generation_forecast` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_جينيراتيون_يمبورت` | `entsoe.entsoe.EntsoePandasClient.query_generation_import` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_حمّل` | `entsoe.entsoe.EntsoePandasClient.query_load` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_حمّل_اند_فوريكاست` | `entsoe.entsoe.EntsoePandasClient.query_load_and_forecast` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_حمّل_فوريكاست` | `entsoe.entsoe.EntsoePandasClient.query_load_forecast` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ستشيدوليد_يكستشانجيس` | `entsoe.entsoe.EntsoePandasClient.query_scheduled_exchanges` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_فيسيكال_كروسبوردير_البورديرس` | `entsoe.entsoe.EntsoePandasClient.query_physical_crossborder_allborders` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_كروسبوردير_فلوس` | `entsoe.entsoe.EntsoePandasClient.query_crossborder_flows` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_كورينت_بالانسينج_حالة` | `entsoe.entsoe.EntsoePandasClient.query_current_balancing_state` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_كونتراكتيد_ريسيرف_اماونت` | `entsoe.entsoe.EntsoePandasClient.query_contracted_reserve_amount` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_كونتراكتيد_ريسيرف_بريسيس` | `entsoe.entsoe.EntsoePandasClient.query_contracted_reserve_prices` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_كونتراكتيد_ريسيرف_بريسيس_بروكوريد_كاباسيتي` | `entsoe.entsoe.EntsoePandasClient.query_contracted_reserve_prices_procured_capacity` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_نيت_بوسيتيون` | `entsoe.entsoe.EntsoePandasClient.query_net_position` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_نيت_ترانسفير_كاباسيتي_دياهيد` | `entsoe.entsoe.EntsoePandasClient.query_net_transfer_capacity_dayahead` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_نيت_ترانسفير_كاباسيتي_مونثاهيد` | `entsoe.entsoe.EntsoePandasClient.query_net_transfer_capacity_monthahead` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_نيت_ترانسفير_كاباسيتي_ويكاهيد` | `entsoe.entsoe.EntsoePandasClient.query_net_transfer_capacity_weekahead` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_نيت_ترانسفير_كاباسيتي_يراهيد` | `entsoe.entsoe.EntsoePandasClient.query_net_transfer_capacity_yearahead` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_وفيريد_كاباسيتي` | `entsoe.entsoe.EntsoePandasClient.query_offered_capacity` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ونافيلابيليتي_ترانسميسيون` | `entsoe.entsoe.EntsoePandasClient.query_unavailability_transmission` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ونافيلابيليتي_من_برودوكتيون_ونيتس` | `entsoe.entsoe.EntsoePandasClient.query_unavailability_of_production_units` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ونافيلابيليتي_من_جينيراتيون_ونيتس` | `entsoe.entsoe.EntsoePandasClient.query_unavailability_of_generation_units` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ونافيلابيليتي_من_وفشور_جريد` | `entsoe.entsoe.EntsoePandasClient.query_unavailability_of_offshore_grid` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ويثدراون_ونافيلابيليتي_من_جينيراتيون_ونيتس` | `entsoe.entsoe.EntsoePandasClient.query_withdrawn_unavailability_of_generation_units` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ويند_اند_سولار_فوريكاست` | `entsoe.entsoe.EntsoePandasClient.query_wind_and_solar_forecast` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_يمبالانك_بريسيس` | `entsoe.entsoe.EntsoePandasClient.query_imbalance_prices` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_يمبالانك_فولوميس` | `entsoe.entsoe.EntsoePandasClient.query_imbalance_volumes` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_يمبورت` | `entsoe.entsoe.EntsoePandasClient.query_import` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ينترادي_بريسيس` | `entsoe.entsoe.EntsoePandasClient.query_intraday_prices` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ينترادي_وفيريد_كاباسيتي` | `entsoe.entsoe.EntsoePandasClient.query_intraday_offered_capacity` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ينترادي_ويند_اند_سولار_فوريكاست` | `entsoe.entsoe.EntsoePandasClient.query_intraday_wind_and_solar_forecast` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ينستاليد_جينيراتيون_كاباسيتي` | `entsoe.entsoe.EntsoePandasClient.query_installed_generation_capacity` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ينستاليد_جينيراتيون_كاباسيتي_بير_ونيت` | `entsoe.entsoe.EntsoePandasClient.query_installed_generation_capacity_per_unit` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_يوم_اهيد_بريسيس` | `entsoe.entsoe.EntsoePandasClient.query_day_ahead_prices` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_يوم_اهيد_بريسيس_لوكال` | `entsoe.entsoe.EntsoePandasClient.query_day_ahead_prices_local` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت` | `entsoe.entsoe.EntsoeRawClient` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_اجريجات_واتير_ريسيرفويرس_اند_هيدرو_ستوراج` | `entsoe.entsoe.EntsoeRawClient.query_aggregate_water_reservoirs_and_hydro_storage` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_اجريجاتيد_بيدس` | `entsoe.entsoe.EntsoeRawClient.query_aggregated_bids` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_اكتيفاتيد_بالانسينج_ينيرجي` | `entsoe.entsoe.EntsoeRawClient.query_activated_balancing_energy` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_اكتيفاتيد_بالانسينج_ينيرجي_بريسيس` | `entsoe.entsoe.EntsoeRawClient.query_activated_balancing_energy_prices` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_بروكوريد_بالانسينج_كاباسيتي` | `entsoe.entsoe.EntsoeRawClient.query_procured_balancing_capacity` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_جينيراتيون` | `entsoe.entsoe.EntsoeRawClient.query_generation` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_جينيراتيون_بير_بلانت` | `entsoe.entsoe.EntsoeRawClient.query_generation_per_plant` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_جينيراتيون_فوريكاست` | `entsoe.entsoe.EntsoeRawClient.query_generation_forecast` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_حمّل` | `entsoe.entsoe.EntsoeRawClient.query_load` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_حمّل_فوريكاست` | `entsoe.entsoe.EntsoeRawClient.query_load_forecast` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ستشيدوليد_يكستشانجيس` | `entsoe.entsoe.EntsoeRawClient.query_scheduled_exchanges` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_كروسبوردير_فلوس` | `entsoe.entsoe.EntsoeRawClient.query_crossborder_flows` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_كورينت_بالانسينج_حالة` | `entsoe.entsoe.EntsoeRawClient.query_current_balancing_state` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_كونتراكتيد_ريسيرف_بريسيس_بروكوريد_كاباسيتي` | `entsoe.entsoe.EntsoeRawClient.query_contracted_reserve_prices_procured_capacity` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_نيت_بوسيتيون` | `entsoe.entsoe.EntsoeRawClient.query_net_position` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_نيت_ترانسفير_كاباسيتي_دياهيد` | `entsoe.entsoe.EntsoeRawClient.query_net_transfer_capacity_dayahead` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_نيت_ترانسفير_كاباسيتي_مونثاهيد` | `entsoe.entsoe.EntsoeRawClient.query_net_transfer_capacity_monthahead` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_نيت_ترانسفير_كاباسيتي_ويكاهيد` | `entsoe.entsoe.EntsoeRawClient.query_net_transfer_capacity_weekahead` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_نيت_ترانسفير_كاباسيتي_يراهيد` | `entsoe.entsoe.EntsoeRawClient.query_net_transfer_capacity_yearahead` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_وفيريد_كاباسيتي` | `entsoe.entsoe.EntsoeRawClient.query_offered_capacity` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ونافيلابيليتي_ترانسميسيون` | `entsoe.entsoe.EntsoeRawClient.query_unavailability_transmission` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ونافيلابيليتي_من_برودوكتيون_ونيتس` | `entsoe.entsoe.EntsoeRawClient.query_unavailability_of_production_units` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ونافيلابيليتي_من_جينيراتيون_ونيتس` | `entsoe.entsoe.EntsoeRawClient.query_unavailability_of_generation_units` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ونافيلابيليتي_من_وفشور_جريد` | `entsoe.entsoe.EntsoeRawClient.query_unavailability_of_offshore_grid` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ويثدراون_ونافيلابيليتي_من_جينيراتيون_ونيتس` | `entsoe.entsoe.EntsoeRawClient.query_withdrawn_unavailability_of_generation_units` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ويند_اند_سولار_فوريكاست` | `entsoe.entsoe.EntsoeRawClient.query_wind_and_solar_forecast` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_يمبالانك_بريسيس` | `entsoe.entsoe.EntsoeRawClient.query_imbalance_prices` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_يمبالانك_فولوميس` | `entsoe.entsoe.EntsoeRawClient.query_imbalance_volumes` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ينترادي_بريسيس` | `entsoe.entsoe.EntsoeRawClient.query_intraday_prices` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ينترادي_وفيريد_كاباسيتي` | `entsoe.entsoe.EntsoeRawClient.query_intraday_offered_capacity` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ينترادي_ويند_اند_سولار_فوريكاست` | `entsoe.entsoe.EntsoeRawClient.query_intraday_wind_and_solar_forecast` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ينستاليد_جينيراتيون_كاباسيتي` | `entsoe.entsoe.EntsoeRawClient.query_installed_generation_capacity` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ينستاليد_جينيراتيون_كاباسيتي_بير_ونيت` | `entsoe.entsoe.EntsoeRawClient.query_installed_generation_capacity_per_unit` | دالة |
| `ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_يوم_اهيد_بريسيس` | `entsoe.entsoe.EntsoeRawClient.query_day_ahead_prices` | دالة |
| `ينتسوي_بارسيرس_جينيراتيون_يليمينت` | `entsoe.parsers.GENERATION_ELEMENT` | ثابت |
| `ينتسوي_بارسيرس_كونسومبتيون_يليمينت` | `entsoe.parsers.CONSUMPTION_ELEMENT` | ثابت |
| `ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_باسيورل` | `entsoe.files.entsoe_files.EntsoeFileClient.BASEURL` | ثابت |
| `ينتسوي_ينتسوي_URL` | `entsoe.entsoe.URL` | ثابت |
