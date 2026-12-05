"""مولّد تلقائياً — مكتبة entsoe_py لـ APL.

مكتبة entsoe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية entsoe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENTSOE_PY_FUNCS = {
    "ينتسوي_بارسيرس_بارس_اجريجاتيد_بيدس": "entsoe.parsers.parse_aggregated_bids",
    "ينتسوي_بارسيرس_بارس_اكتيفاتيد_بالانسينج_ينيرجي_بريسيس": "entsoe.parsers.parse_activated_balancing_energy_prices",
    "ينتسوي_بارسيرس_بارس_بروكوريد_بالانسينج_كاباسيتي": "entsoe.parsers.parse_procured_balancing_capacity",
    "ينتسوي_بارسيرس_بارس_بروكوريد_بالانسينج_كاباسيتي_اضمم": "entsoe.parsers.parse_procured_balancing_capacity_zip",
    "ينتسوي_بارسيرس_بارس_بريسيس": "entsoe.parsers.parse_prices",
    "ينتسوي_بارسيرس_بارس_جينيراتيون": "entsoe.parsers.parse_generation",
    "ينتسوي_بارسيرس_بارس_كروسبوردير_فلوس": "entsoe.parsers.parse_crossborder_flows",
    "ينتسوي_بارسيرس_بارس_كونتراكتيد_ريسيرف": "entsoe.parsers.parse_contracted_reserve",
    "ينتسوي_بارسيرس_بارس_كونتراكتيد_ريسيرف_اضمم": "entsoe.parsers.parse_contracted_reserve_zip",
    "ينتسوي_بارسيرس_بارس_لودس": "entsoe.parsers.parse_loads",
    "ينتسوي_بارسيرس_بارس_نيتبوسيتيونس": "entsoe.parsers.parse_netpositions",
    "ينتسوي_بارسيرس_بارس_واتير_هيدرو": "entsoe.parsers.parse_water_hydro",
    "ينتسوي_بارسيرس_بارس_وفشور_ونافيلابيليتي": "entsoe.parsers.parse_offshore_unavailability",
    "ينتسوي_بارسيرس_بارس_ونافيلابيليتيس": "entsoe.parsers.parse_unavailabilities",
    "ينتسوي_بارسيرس_بارس_يمبالانك_بريسيس": "entsoe.parsers.parse_imbalance_prices",
    "ينتسوي_بارسيرس_بارس_يمبالانك_بريسيس_اضمم": "entsoe.parsers.parse_imbalance_prices_zip",
    "ينتسوي_بارسيرس_بارس_يمبالانك_فولوميس": "entsoe.parsers.parse_imbalance_volumes",
    "ينتسوي_بارسيرس_بارس_يمبالانك_فولوميس_اضمم": "entsoe.parsers.parse_imbalance_volumes_zip",
    "ينتسوي_بارسيرس_بارس_ينستاليد_كاباسيتي_بير_بلانت": "entsoe.parsers.parse_installed_capacity_per_plant",
    "ينتسوي_ديكوراتورس_إعادة_محاولة": "entsoe.decorators.retry",
    "ينتسوي_ديكوراتورس_باجيناتيد": "entsoe.decorators.paginated",
    "ينتسوي_ديكوراتورس_دوكومينتس_ليميتيد": "entsoe.decorators.documents_limited",
    "ينتسوي_ديكوراتورس_ديدوبليكات_دوكومينتس_ليميتيد": "entsoe.decorators.deduplicate_documents_limited",
    "ينتسوي_ديكوراتورس_سنة_ليميتيد": "entsoe.decorators.year_limited",
    "ينتسوي_ديكوراتورس_شهر_ليميتيد": "entsoe.decorators.month_limited",
    "ينتسوي_ديكوراتورس_يوم_ليميتيد": "entsoe.decorators.day_limited",
    "ينتسوي_فيليس_ديكوراتورس_تشيك_منتهي": "entsoe.files.decorators.check_expired",
    "ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت": "entsoe.files.entsoe_files.EntsoeFileClient",
    "ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_دونلود_سينجل_ملف": "entsoe.files.entsoe_files.EntsoeFileClient.download_single_file",
    "ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_دونلود_سينجل_ملف_راو": "entsoe.files.entsoe_files.EntsoeFileClient.download_single_file_raw",
    "ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_دونلود_مولتيبل_فيليس": "entsoe.files.entsoe_files.EntsoeFileClient.download_multiple_files",
    "ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_دونلود_مولتيبل_فيليس_راو": "entsoe.files.entsoe_files.EntsoeFileClient.download_multiple_files_raw",
    "ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_قائمة_فولدير": "entsoe.files.entsoe_files.EntsoeFileClient.list_folder",
    "ينتسوي_مابينجس_اري": "entsoe.mappings.Area",
    "ينتسوي_مابينجس_اري_يملك_كود": "entsoe.mappings.Area.has_code",
    "ينتسوي_مابينجس_لوكوب_اري": "entsoe.mappings.lookup_area",
    "ينتسوي_ميسك_بيرويس": "entsoe.misc.pairwise",
    "ينتسوي_ميسك_سنة_بلوكس": "entsoe.misc.year_blocks",
    "ينتسوي_ميسك_شهر_بلوكس": "entsoe.misc.month_blocks",
    "ينتسوي_ميسك_يوم_بلوكس": "entsoe.misc.day_blocks",
    "ينتسوي_وتيلس_تشيك_جديد_اري_كوديس": "entsoe.utils.check_new_area_codes",
    "ينتسوي_يكسيبتيونس_باجيناتيون_خطأ": "entsoe.exceptions.PaginationError",
    "ينتسوي_يكسيبتيونس_نو_ماتشينج_بيانات_خطأ": "entsoe.exceptions.NoMatchingDataError",
    "ينتسوي_يكسيبتيونس_ينفاليد_PSR_نوع_خطأ": "entsoe.exceptions.InvalidPSRTypeError",
    "ينتسوي_يكسيبتيونس_ينفاليد_باراميتير_خطأ": "entsoe.exceptions.InvalidParameterError",
    "ينتسوي_يكسيبتيونس_ينفاليد_بوسينيس_باراميتير_خطأ": "entsoe.exceptions.InvalidBusinessParameterError",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت": "entsoe.entsoe.EntsoePandasClient",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_اجريجات_واتير_ريسيرفويرس_اند_هيدرو_ستوراج": "entsoe.entsoe.EntsoePandasClient.query_aggregate_water_reservoirs_and_hydro_storage",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_اجريجاتيد_بيدس": "entsoe.entsoe.EntsoePandasClient.query_aggregated_bids",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_اكتيفاتيد_بالانسينج_ينيرجي": "entsoe.entsoe.EntsoePandasClient.query_activated_balancing_energy",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_اكتيفاتيد_بالانسينج_ينيرجي_بريسيس": "entsoe.entsoe.EntsoePandasClient.query_activated_balancing_energy_prices",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_بروكوريد_بالانسينج_كاباسيتي": "entsoe.entsoe.EntsoePandasClient.query_procured_balancing_capacity",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_جينيراتيون": "entsoe.entsoe.EntsoePandasClient.query_generation",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_جينيراتيون_بير_بلانت": "entsoe.entsoe.EntsoePandasClient.query_generation_per_plant",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_جينيراتيون_فوريكاست": "entsoe.entsoe.EntsoePandasClient.query_generation_forecast",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_جينيراتيون_يمبورت": "entsoe.entsoe.EntsoePandasClient.query_generation_import",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_حمّل": "entsoe.entsoe.EntsoePandasClient.query_load",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_حمّل_اند_فوريكاست": "entsoe.entsoe.EntsoePandasClient.query_load_and_forecast",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_حمّل_فوريكاست": "entsoe.entsoe.EntsoePandasClient.query_load_forecast",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ستشيدوليد_يكستشانجيس": "entsoe.entsoe.EntsoePandasClient.query_scheduled_exchanges",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_فيسيكال_كروسبوردير_البورديرس": "entsoe.entsoe.EntsoePandasClient.query_physical_crossborder_allborders",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_كروسبوردير_فلوس": "entsoe.entsoe.EntsoePandasClient.query_crossborder_flows",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_كورينت_بالانسينج_حالة": "entsoe.entsoe.EntsoePandasClient.query_current_balancing_state",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_كونتراكتيد_ريسيرف_اماونت": "entsoe.entsoe.EntsoePandasClient.query_contracted_reserve_amount",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_كونتراكتيد_ريسيرف_بريسيس": "entsoe.entsoe.EntsoePandasClient.query_contracted_reserve_prices",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_كونتراكتيد_ريسيرف_بريسيس_بروكوريد_كاباسيتي": "entsoe.entsoe.EntsoePandasClient.query_contracted_reserve_prices_procured_capacity",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_نيت_بوسيتيون": "entsoe.entsoe.EntsoePandasClient.query_net_position",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_نيت_ترانسفير_كاباسيتي_دياهيد": "entsoe.entsoe.EntsoePandasClient.query_net_transfer_capacity_dayahead",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_نيت_ترانسفير_كاباسيتي_مونثاهيد": "entsoe.entsoe.EntsoePandasClient.query_net_transfer_capacity_monthahead",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_نيت_ترانسفير_كاباسيتي_ويكاهيد": "entsoe.entsoe.EntsoePandasClient.query_net_transfer_capacity_weekahead",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_نيت_ترانسفير_كاباسيتي_يراهيد": "entsoe.entsoe.EntsoePandasClient.query_net_transfer_capacity_yearahead",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_وفيريد_كاباسيتي": "entsoe.entsoe.EntsoePandasClient.query_offered_capacity",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ونافيلابيليتي_ترانسميسيون": "entsoe.entsoe.EntsoePandasClient.query_unavailability_transmission",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ونافيلابيليتي_من_برودوكتيون_ونيتس": "entsoe.entsoe.EntsoePandasClient.query_unavailability_of_production_units",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ونافيلابيليتي_من_جينيراتيون_ونيتس": "entsoe.entsoe.EntsoePandasClient.query_unavailability_of_generation_units",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ونافيلابيليتي_من_وفشور_جريد": "entsoe.entsoe.EntsoePandasClient.query_unavailability_of_offshore_grid",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ويثدراون_ونافيلابيليتي_من_جينيراتيون_ونيتس": "entsoe.entsoe.EntsoePandasClient.query_withdrawn_unavailability_of_generation_units",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ويند_اند_سولار_فوريكاست": "entsoe.entsoe.EntsoePandasClient.query_wind_and_solar_forecast",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_يمبالانك_بريسيس": "entsoe.entsoe.EntsoePandasClient.query_imbalance_prices",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_يمبالانك_فولوميس": "entsoe.entsoe.EntsoePandasClient.query_imbalance_volumes",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_يمبورت": "entsoe.entsoe.EntsoePandasClient.query_import",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ينترادي_بريسيس": "entsoe.entsoe.EntsoePandasClient.query_intraday_prices",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ينترادي_وفيريد_كاباسيتي": "entsoe.entsoe.EntsoePandasClient.query_intraday_offered_capacity",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ينترادي_ويند_اند_سولار_فوريكاست": "entsoe.entsoe.EntsoePandasClient.query_intraday_wind_and_solar_forecast",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ينستاليد_جينيراتيون_كاباسيتي": "entsoe.entsoe.EntsoePandasClient.query_installed_generation_capacity",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_ينستاليد_جينيراتيون_كاباسيتي_بير_ونيت": "entsoe.entsoe.EntsoePandasClient.query_installed_generation_capacity_per_unit",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_يوم_اهيد_بريسيس": "entsoe.entsoe.EntsoePandasClient.query_day_ahead_prices",
    "ينتسوي_ينتسوي_ينتسوي_بانداس_كلينت_كويري_يوم_اهيد_بريسيس_لوكال": "entsoe.entsoe.EntsoePandasClient.query_day_ahead_prices_local",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت": "entsoe.entsoe.EntsoeRawClient",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_اجريجات_واتير_ريسيرفويرس_اند_هيدرو_ستوراج": "entsoe.entsoe.EntsoeRawClient.query_aggregate_water_reservoirs_and_hydro_storage",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_اجريجاتيد_بيدس": "entsoe.entsoe.EntsoeRawClient.query_aggregated_bids",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_اكتيفاتيد_بالانسينج_ينيرجي": "entsoe.entsoe.EntsoeRawClient.query_activated_balancing_energy",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_اكتيفاتيد_بالانسينج_ينيرجي_بريسيس": "entsoe.entsoe.EntsoeRawClient.query_activated_balancing_energy_prices",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_بروكوريد_بالانسينج_كاباسيتي": "entsoe.entsoe.EntsoeRawClient.query_procured_balancing_capacity",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_جينيراتيون": "entsoe.entsoe.EntsoeRawClient.query_generation",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_جينيراتيون_بير_بلانت": "entsoe.entsoe.EntsoeRawClient.query_generation_per_plant",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_جينيراتيون_فوريكاست": "entsoe.entsoe.EntsoeRawClient.query_generation_forecast",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_حمّل": "entsoe.entsoe.EntsoeRawClient.query_load",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_حمّل_فوريكاست": "entsoe.entsoe.EntsoeRawClient.query_load_forecast",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ستشيدوليد_يكستشانجيس": "entsoe.entsoe.EntsoeRawClient.query_scheduled_exchanges",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_كروسبوردير_فلوس": "entsoe.entsoe.EntsoeRawClient.query_crossborder_flows",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_كورينت_بالانسينج_حالة": "entsoe.entsoe.EntsoeRawClient.query_current_balancing_state",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_كونتراكتيد_ريسيرف_بريسيس_بروكوريد_كاباسيتي": "entsoe.entsoe.EntsoeRawClient.query_contracted_reserve_prices_procured_capacity",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_نيت_بوسيتيون": "entsoe.entsoe.EntsoeRawClient.query_net_position",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_نيت_ترانسفير_كاباسيتي_دياهيد": "entsoe.entsoe.EntsoeRawClient.query_net_transfer_capacity_dayahead",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_نيت_ترانسفير_كاباسيتي_مونثاهيد": "entsoe.entsoe.EntsoeRawClient.query_net_transfer_capacity_monthahead",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_نيت_ترانسفير_كاباسيتي_ويكاهيد": "entsoe.entsoe.EntsoeRawClient.query_net_transfer_capacity_weekahead",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_نيت_ترانسفير_كاباسيتي_يراهيد": "entsoe.entsoe.EntsoeRawClient.query_net_transfer_capacity_yearahead",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_وفيريد_كاباسيتي": "entsoe.entsoe.EntsoeRawClient.query_offered_capacity",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ونافيلابيليتي_ترانسميسيون": "entsoe.entsoe.EntsoeRawClient.query_unavailability_transmission",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ونافيلابيليتي_من_برودوكتيون_ونيتس": "entsoe.entsoe.EntsoeRawClient.query_unavailability_of_production_units",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ونافيلابيليتي_من_جينيراتيون_ونيتس": "entsoe.entsoe.EntsoeRawClient.query_unavailability_of_generation_units",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ونافيلابيليتي_من_وفشور_جريد": "entsoe.entsoe.EntsoeRawClient.query_unavailability_of_offshore_grid",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ويثدراون_ونافيلابيليتي_من_جينيراتيون_ونيتس": "entsoe.entsoe.EntsoeRawClient.query_withdrawn_unavailability_of_generation_units",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ويند_اند_سولار_فوريكاست": "entsoe.entsoe.EntsoeRawClient.query_wind_and_solar_forecast",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_يمبالانك_بريسيس": "entsoe.entsoe.EntsoeRawClient.query_imbalance_prices",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_يمبالانك_فولوميس": "entsoe.entsoe.EntsoeRawClient.query_imbalance_volumes",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ينترادي_بريسيس": "entsoe.entsoe.EntsoeRawClient.query_intraday_prices",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ينترادي_وفيريد_كاباسيتي": "entsoe.entsoe.EntsoeRawClient.query_intraday_offered_capacity",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ينترادي_ويند_اند_سولار_فوريكاست": "entsoe.entsoe.EntsoeRawClient.query_intraday_wind_and_solar_forecast",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ينستاليد_جينيراتيون_كاباسيتي": "entsoe.entsoe.EntsoeRawClient.query_installed_generation_capacity",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_ينستاليد_جينيراتيون_كاباسيتي_بير_ونيت": "entsoe.entsoe.EntsoeRawClient.query_installed_generation_capacity_per_unit",
    "ينتسوي_ينتسوي_ينتسوي_راو_كلينت_كويري_يوم_اهيد_بريسيس": "entsoe.entsoe.EntsoeRawClient.query_day_ahead_prices",
}

ENTSOE_PY_CONSTS = {
    "ينتسوي_بارسيرس_جينيراتيون_يليمينت": "entsoe.parsers.GENERATION_ELEMENT",
    "ينتسوي_بارسيرس_كونسومبتيون_يليمينت": "entsoe.parsers.CONSUMPTION_ELEMENT",
    "ينتسوي_فيليس_ينتسوي_فيليس_ينتسوي_ملف_كلينت_باسيورل": "entsoe.files.entsoe_files.EntsoeFileClient.BASEURL",
    "ينتسوي_ينتسوي_URL": "entsoe.entsoe.URL",
}

IMPORT_MODULES = ['entsoe', 'entsoe.decorators', 'entsoe.entsoe', 'entsoe.exceptions', 'entsoe.files.decorators', 'entsoe.files.entsoe_files', 'entsoe.mappings', 'entsoe.misc', 'entsoe.parsers', 'entsoe.utils']
IMPORT_CHECK = r"(?<![\w.])(?:entsoe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENTSOE_PY_HELP = [
    "# entsoe_py - مكتبة entsoe للغة APL",
]

_ENTSOE_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _entsoe_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENTSOE_PY_CONSTS:
        return ENTSOE_PY_CONSTS[word]
    if word in ENTSOE_PY_FUNCS:
        return ENTSOE_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENTSOE_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENTSOE_PY_TOKEN.sub(_entsoe_py_replace, text)
