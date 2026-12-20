"""مولّد تلقائياً — مكتبة pyicat_plus لـ APL.

مكتبة pyicat_plus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyicat_plus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYICAT_PLUS_FUNCS = {
    "باي_أي_كات_ابس_أضف_فيليس_أضف_ستور_باراميتيرس": "pyicat_plus.apps.add_files.add_store_parameters",
    "باي_أي_كات_ابس_أضف_فيليس_إنشاء_ارجومينت_بارسير": "pyicat_plus.apps.add_files.create_argument_parser",
    "باي_أي_كات_ابس_أضف_فيليس_ابلي_ستور_باراميتيرس": "pyicat_plus.apps.add_files.apply_store_parameters",
    "باي_أي_كات_ابس_أضف_فيليس_مين": "pyicat_plus.apps.add_files.main",
    "باي_أي_كات_ابس_ستور_بروسيسيد_أضف_بروسيس_باراميتيرس": "pyicat_plus.apps.store_processed.add_process_parameters",
    "باي_أي_كات_ابس_ستور_بروسيسيد_إنشاء_ارجومينت_بارسير": "pyicat_plus.apps.store_processed.create_argument_parser",
    "باي_أي_كات_ابس_ستور_بروسيسيد_ابلي_بروسيس_باراميتيرس": "pyicat_plus.apps.store_processed.apply_process_parameters",
    "باي_أي_كات_ابس_ستور_بروسيسيد_مين": "pyicat_plus.apps.store_processed.main",
    "باي_أي_كات_ابس_ستور_راو_أضف_ستور_باراميتيرس": "pyicat_plus.apps.store_raw.add_store_parameters",
    "باي_أي_كات_ابس_ستور_راو_إنشاء_ارجومينت_بارسير": "pyicat_plus.apps.store_raw.create_argument_parser",
    "باي_أي_كات_ابس_ستور_راو_ابلي_ستور_باراميتيرس": "pyicat_plus.apps.store_raw.apply_store_parameters",
    "باي_أي_كات_ابس_ستور_راو_مين": "pyicat_plus.apps.store_raw.main",
    "باي_أي_كات_ابس_ستور_فروم_ملف_أضف_ستور_باراميتيرس": "pyicat_plus.apps.store_from_file.add_store_parameters",
    "باي_أي_كات_ابس_ستور_فروم_ملف_إنشاء_ارجومينت_بارسير": "pyicat_plus.apps.store_from_file.create_argument_parser",
    "باي_أي_كات_ابس_ستور_فروم_ملف_ابلي_ستور_باراميتيرس": "pyicat_plus.apps.store_from_file.apply_store_parameters",
    "باي_أي_كات_ابس_ستور_فروم_ملف_مين": "pyicat_plus.apps.store_from_file.main",
    "باي_أي_كات_ابس_يكات_اس_نيكسوس_إنشاء_ارجومينت_بارسير": "pyicat_plus.apps.icat_as_nexus.create_argument_parser",
    "باي_أي_كات_ابس_يكات_اس_نيكسوس_ساف_يكات_اس_نيكسوس": "pyicat_plus.apps.icat_as_nexus.save_icat_as_nexus",
    "باي_أي_كات_ابس_يكات_اس_نيكسوس_مين": "pyicat_plus.apps.icat_as_nexus.main",
    "باي_أي_كات_كلينت_أنواع_ارتشيف_ستاتوس_ليفيل": "pyicat_plus.client.types.ArchiveStatusLevel",
    "باي_أي_كات_كلينت_أنواع_ارتشيف_ستاتوس_نوع": "pyicat_plus.client.types.ArchiveStatusType",
    "باي_أي_كات_كلينت_أنواع_داتاسيت": "pyicat_plus.client.types.Dataset",
    "باي_أي_كات_كلينت_أنواع_داتاسيت_اس_قاموس": "pyicat_plus.client.types.Dataset.as_dict",
    "باي_أي_كات_كلينت_أنواع_داتاسيت_فروم_قاموس": "pyicat_plus.client.types.Dataset.from_dict",
    "باي_أي_كات_كلينت_أنواع_داتاسيت_ميتاداتا": "pyicat_plus.client.types.DatasetMetadata",
    "باي_أي_كات_كلينت_أنواع_داتاسيت_يد": "pyicat_plus.client.types.DatasetId",
    "باي_أي_كات_كلينت_أنواع_داتاسيت_يد_فروم_مسار": "pyicat_plus.client.types.DatasetId.from_path",
    "باي_أي_كات_كلينت_مين_يكات_كلينت": "pyicat_plus.client.main.IcatClient",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_أضف_فيليس": "pyicat_plus.client.main.IcatClient.add_files",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_بدء_ينفيستيجاتيون": "pyicat_plus.client.main.IcatClient.start_investigation",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_بارسيلس_حسب": "pyicat_plus.client.main.IcatClient.get_parcels_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_داتاسيتس_حسب": "pyicat_plus.client.main.IcatClient.get_datasets_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_داتافيليس_حسب": "pyicat_plus.client.main.IcatClient.get_datafiles_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_سامبليس_حسب": "pyicat_plus.client.main.IcatClient.get_samples_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_سيسيون_ينفورماتيون": "pyicat_plus.client.main.IcatClient.get_session_information",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_عينة_فيليس_حسب": "pyicat_plus.client.main.IcatClient.get_sample_files_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_عينة_فيليس_ينفورماتيون_حسب": "pyicat_plus.client.main.IcatClient.get_sample_files_information_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_عينة_ميتاداتا_حسب": "pyicat_plus.client.main.IcatClient.get_sample_metadata_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_عينة_ينفورماتيون_قائمة_حسب": "pyicat_plus.client.main.IcatClient.get_sample_information_list_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_مينتيد_دويس_حسب": "pyicat_plus.client.main.IcatClient.get_minted_dois_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_ينفيستيجاتيون_أنواع": "pyicat_plus.client.main.IcatClient.get_investigation_types",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_ينفيستيجاتيون_وسيرس": "pyicat_plus.client.main.IcatClient.get_investigation_users",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_جلب_ينفيستيجاتيونس_حسب": "pyicat_plus.client.main.IcatClient.get_investigations_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_حدّث_ارتشيف_ريستور_ستاتوس": "pyicat_plus.client.main.IcatClient.update_archive_restore_status",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_حدّث_بارسيل_عنصر": "pyicat_plus.client.main.IcatClient.update_parcel_item",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_حدّث_ميتاداتا": "pyicat_plus.client.main.IcatClient.update_metadata",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_دو_سجل_ين": "pyicat_plus.client.main.IcatClient.do_log_in",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_دونلود_ملف_حسب": "pyicat_plus.client.main.IcatClient.download_file_by",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_ديسكونيكت": "pyicat_plus.client.main.IcatClient.disconnect",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_ريجيستيريد_داتاسيت_يدس": "pyicat_plus.client.main.IcatClient.registered_dataset_ids",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_ريجيستيريد_داتاسيتس": "pyicat_plus.client.main.IcatClient.registered_datasets",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_ريستشيدول_ينفيستيجاتيون": "pyicat_plus.client.main.IcatClient.reschedule_investigation",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_ستور_بروسيسيد_بيانات": "pyicat_plus.client.main.IcatClient.store_processed_data",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_ستور_داتاسيت": "pyicat_plus.client.main.IcatClient.store_dataset",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_ستور_داتاسيت_فروم_ملف": "pyicat_plus.client.main.IcatClient.store_dataset_from_file",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_سيند_بيناري_بيانات": "pyicat_plus.client.main.IcatClient.send_binary_data",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_سيند_بيناري_ملف": "pyicat_plus.client.main.IcatClient.send_binary_file",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_سيند_ميساج": "pyicat_plus.client.main.IcatClient.send_message",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_سيند_نص_ملف": "pyicat_plus.client.main.IcatClient.send_text_file",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_ينفيستيجاتيون_سوماري": "pyicat_plus.client.main.IcatClient.investigation_summary",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_ينفيستيجاتيون_معلومات": "pyicat_plus.client.main.IcatClient.investigation_info",
    "باي_أي_كات_كلينت_مين_يكات_كلينت_ينفيستيجاتيون_معلومات_نص": "pyicat_plus.client.main.IcatClient.investigation_info_string",
    "باي_أي_كات_كونكورينسي_انتظار_بروسيس": "pyicat_plus.concurrency.wait_process",
    "باي_أي_كات_كونكورينسي_سباون": "pyicat_plus.concurrency.spawn",
    "باي_أي_كات_كونكورينسي_فلوش_كويوي": "pyicat_plus.concurrency.flush_queue",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_أضف_تابل": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.add_table",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_أضف_سجل_ملف": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.add_log_file",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_أضف_معلومات": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.add_info",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_أضف_وارنينج": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.add_warning",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_أضف_يماج": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.add_image",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_بدء_يماج_قائمة": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.start_image_list",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_جلب_قاموس_ريبورت": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.get_dict_report",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_ريندير_جسون": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.render_json",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_ريندير_هتمل": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.render_html",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_ضبط_تيتل": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.set_title",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_نهاية_يماج_قائمة": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.end_image_list",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_دراك_ريبورت_بويلدير_يسكاب_تشاراكتيرس": "pyicat_plus.metadata.drac_report_builder.DracReportBuilder.escape_characters",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_حمّل_يكات_فيلدس": "pyicat_plus.metadata.definitions.load_icat_fields",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_ميسينج_يكات_فيلد_ناميس": "pyicat_plus.metadata.definitions.missing_icat_field_names",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد": "pyicat_plus.metadata.definitions.IcatField",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد_جمّع": "pyicat_plus.metadata.definitions.IcatFieldGroup",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد_جمّع_تكرار_جراوبس": "pyicat_plus.metadata.definitions.IcatFieldGroup.iter_groups",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد_جمّع_تكرار_جراوبس_ويث_نوع": "pyicat_plus.metadata.definitions.IcatFieldGroup.iter_groups_with_type",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد_جمّع_تكرار_جمّع_ناميس": "pyicat_plus.metadata.definitions.IcatFieldGroup.iter_group_names",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد_جمّع_تكرار_عناصر_ويث_نود_يد_سوفيكس": "pyicat_plus.metadata.definitions.IcatFieldGroup.iter_items_with_node_id_suffix",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد_جمّع_تكرار_فيلد_ناميس": "pyicat_plus.metadata.definitions.IcatFieldGroup.iter_field_names",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد_جمّع_تكرار_فيلدس": "pyicat_plus.metadata.definitions.IcatFieldGroup.iter_fields",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد_جمّع_جلب_فيلد_ويث_فيلد_اسم": "pyicat_plus.metadata.definitions.IcatFieldGroup.get_field_with_field_name",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد_جمّع_فاليد_فيلد_اسم": "pyicat_plus.metadata.definitions.IcatFieldGroup.valid_field_name",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلد_جمّع_ناميسباك": "pyicat_plus.metadata.definitions.IcatFieldGroup.namespace",
    "باي_أي_كات_ميتاداتا_ديفينيتيونس_يكات_فيلدس_ساورك": "pyicat_plus.metadata.definitions.icat_fields_source",
    "باي_أي_كات_ميتاداتا_فاليداتيون_فاليدات_داتاسيت_ميتاداتا": "pyicat_plus.metadata.validation.validate_dataset_metadata",
    "باي_أي_كات_ميتاداتا_ناميسباك_غلاف_ناميسباك_غلاف": "pyicat_plus.metadata.namespace_wrapper.NamespaceWrapper",
    "باي_أي_كات_ميتاداتا_ناميسباك_غلاف_ناميسباك_غلاف_جلب_كونتينت": "pyicat_plus.metadata.namespace_wrapper.NamespaceWrapper.get_content",
    "باي_أي_كات_ميتاداتا_نيكسوس_إنشاء_نكستريديكت": "pyicat_plus.metadata.nexus.create_nxtreedict",
    "باي_أي_كات_ميتاداتا_نيكسوس_اس_نكستيب": "pyicat_plus.metadata.nexus.as_nxtype",
    "باي_أي_كات_وتيلس_سجل_وتيلس_باسيك_إعداد": "pyicat_plus.utils.log_utils.basic_config",
    "باي_أي_كات_وتيلس_ماكسيزيديكت_أقصى_حجم_قاموس": "pyicat_plus.utils.maxsizedict.MaxSizeDict",
    "باي_أي_كات_وتيلس_هتمل_وتيلس_هتمل_باج": "pyicat_plus.utils.html_utils.HtmlPage",
    "باي_أي_كات_وتيلس_هتمل_وتيلس_هتمل_باج_يسكاب": "pyicat_plus.utils.html_utils.HtmlPage.escape",
    "باي_أي_كات_وتيلس_هتمل_وتيلس_هتمل_باج_ينيت": "pyicat_plus.utils.html_utils.HtmlPage.init",
    "باي_أي_كات_وتيلس_ورل_نورماليز_ورل": "pyicat_plus.utils.url.normalize_url",
    "باي_أي_كات_يرورس_وارن": "pyicat_plus.errors.warn",
    "باي_أي_كات_يرورس_يكات_زائد_كونيكتيون_خطأ": "pyicat_plus.errors.IcatPlusConnectionError",
    "باي_أي_كات_يرورس_يكات_زائد_كونيكتيون_خطأ_فروم_هتب_خطأ": "pyicat_plus.errors.IcatPlusConnectionError.from_http_error",
    "باي_أي_كات_يرورس_يكات_زائد_هتب_خطأ": "pyicat_plus.errors.IcatPlusHttpError",
    "باي_أي_كات_يرورس_يكات_زائد_هتب_خطأ_فروم_ابي_استثناء": "pyicat_plus.errors.IcatPlusHttpError.from_api_exception",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_ديبريكاتيد_وارنينج": "pyicat_plus.errors.IcatMetadataDeprecatedWarning",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_سيرياليزاتيون_خطأ": "pyicat_plus.errors.IcatMetadataSerializationError",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_فاليداتيون_خطأ": "pyicat_plus.errors.IcatMetadataValidationError",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_فاليداتيون_وارنينج": "pyicat_plus.errors.IcatMetadataValidationWarning",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_فوتور_وارنينج": "pyicat_plus.errors.IcatMetadataFutureWarning",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_يسوي": "pyicat_plus.errors.IcatMetadataIssue",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_يسوي_كيند": "pyicat_plus.errors.IcatMetadataIssueKind",
    "باي_أي_كات_يرورس_ينفاليد_وارن_ور_ريس": "pyicat_plus.errors.invalid_warn_or_raise",
}

PYICAT_PLUS_CONSTS = {
    "باي_أي_كات_كلينت_ديفاولتس_ADD_FILES_QUEUE": "pyicat_plus.client.defaults.ADD_FILES_QUEUE",
    "باي_أي_كات_كلينت_ديفاولتس_ارتشيف_QUEUE": "pyicat_plus.client.defaults.ARCHIVE_QUEUE",
    "باي_أي_كات_كلينت_ديفاولتس_حدّث_ميتاداتا_QUEUE": "pyicat_plus.client.defaults.UPDATE_METADATA_QUEUE",
    "باي_أي_كات_كلينت_ديفاولتس_ريستشيدول_ينفيستيجاتيون_QUEUE": "pyicat_plus.client.defaults.RESCHEDULE_INVESTIGATION_QUEUE",
    "باي_أي_كات_كلينت_ديفاولتس_ميتاداتا_QUEUE": "pyicat_plus.client.defaults.METADATA_QUEUE",
    "باي_أي_كات_كلينت_ديفاولتس_يلوجبوك_TOKEN": "pyicat_plus.client.defaults.ELOGBOOK_TOKEN",
    "باي_أي_كات_كونكورينسي_جيفينت_باتشيد": "pyicat_plus.concurrency.GEVENT_PATCHED",
    "باي_أي_كات_ميتاداتا_دراك_ريبورت_بويلدير_ريبورت_فيرسيون": "pyicat_plus.metadata.drac_report_builder.REPORT_VERSION",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_يسوي_كيند_ديبريكاتيد": "pyicat_plus.errors.IcatMetadataIssueKind.DEPRECATED",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_يسوي_كيند_سيرياليزاتيون": "pyicat_plus.errors.IcatMetadataIssueKind.SERIALIZATION",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_يسوي_كيند_ميسينج": "pyicat_plus.errors.IcatMetadataIssueKind.MISSING",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_يسوي_كيند_وارنينج": "pyicat_plus.errors.IcatMetadataIssueKind.WARNING",
    "باي_أي_كات_يرورس_يكات_ميتاداتا_يسوي_كيند_ينفاليد": "pyicat_plus.errors.IcatMetadataIssueKind.INVALID",
}

IMPORT_MODULES = ['pyicat_plus', 'pyicat_plus.apps.add_files', 'pyicat_plus.apps.icat_as_nexus', 'pyicat_plus.apps.store_from_file', 'pyicat_plus.apps.store_processed', 'pyicat_plus.apps.store_raw', 'pyicat_plus.client.defaults', 'pyicat_plus.client.main', 'pyicat_plus.client.types', 'pyicat_plus.concurrency', 'pyicat_plus.errors', 'pyicat_plus.metadata.definitions', 'pyicat_plus.metadata.drac_report_builder', 'pyicat_plus.metadata.namespace_wrapper', 'pyicat_plus.metadata.nexus', 'pyicat_plus.metadata.validation', 'pyicat_plus.utils.html_utils', 'pyicat_plus.utils.log_utils', 'pyicat_plus.utils.maxsizedict', 'pyicat_plus.utils.url']
IMPORT_CHECK = r"(?<![\w.])(?:pyicat_plus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYICAT_PLUS_HELP = [
    "# pyicat_plus - مكتبة pyicat_plus للغة APL",
]

_PYICAT_PLUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyicat_plus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYICAT_PLUS_CONSTS:
        return PYICAT_PLUS_CONSTS[word]
    if word in PYICAT_PLUS_FUNCS:
        return PYICAT_PLUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYICAT_PLUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYICAT_PLUS_TOKEN.sub(_pyicat_plus_replace, text)
