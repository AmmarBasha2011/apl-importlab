# مكتبة importlab للغة APL

مكتبة importlab للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `importlab`.

## التثبيت

```
عمار مكتبة تحميل importlab
```

أو من داخل مشروعك:

```apl
استورد importlab
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `importlab`، فلازم تكون متسطبة:

```
pip install importlab
```

## الكلمات اللي بتضيفها

**109 عنصراً عربياً** (الدوال: 109، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يمبورتلاب_اوتبوت_برينت_تري` | `importlab.output.print_tree` | دالة |
| `يمبورتلاب_اوتبوت_برينت_توبولوجيكال_رتّب` | `importlab.output.print_topological_sort` | دالة |
| `يمبورتلاب_اوتبوت_برينت_ونريدابل_فيليس` | `importlab.output.print_unreadable_files` | دالة |
| `يمبورتلاب_اوتبوت_برينت_ونريسولفيد_ديبيندينسيس` | `importlab.output.print_unresolved_dependencies` | دالة |
| `يمبورتلاب_اوتبوت_فورمات_ملف_نود` | `importlab.output.format_file_node` | دالة |
| `يمبورتلاب_اوتبوت_فورمات_نود` | `importlab.output.format_node` | دالة |
| `يمبورتلاب_اوتبوت_فورماتيد_ديبس_قائمة` | `importlab.output.formatted_deps_list` | دالة |
| `يمبورتلاب_اوتبوت_ميب_شو_ونريدابل` | `importlab.output.maybe_show_unreadable` | دالة |
| `يمبورتلاب_اوتبوت_ينسبيكت_جراف` | `importlab.output.inspect_graph` | دالة |
| `يمبورتلاب_بارسيبي_بارس_خطأ` | `importlab.parsepy.ParseError` | دالة |
| `يمبورتلاب_بارسيبي_جلب_يمبورتس` | `importlab.parsepy.get_imports` | دالة |
| `يمبورتلاب_بارسيبي_يمبورت_ستاتيمينت` | `importlab.parsepy.ImportStatement` | دالة |
| `يمبورتلاب_بارسيبي_يمبورت_ستاتيمينت_هل_ريلاتيف` | `importlab.parsepy.ImportStatement.is_relative` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف` | `importlab.graph.DependencyGraph` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_أضف_ساورك_ملف` | `importlab.graph.DependencyGraph.add_source_file` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_أضف_ملف` | `importlab.graph.DependencyGraph.add_file` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_أضف_ملف_ريكورسيف` | `importlab.graph.DependencyGraph.add_file_recursive` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_بويلد` | `importlab.graph.DependencyGraph.build` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_جلب_ساورك_ملف_بروفينانك` | `importlab.graph.DependencyGraph.get_source_file_provenance` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_جلب_كل_ونريسولفيد` | `importlab.graph.DependencyGraph.get_all_unresolved` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_جلب_ملف_ديبس` | `importlab.graph.DependencyGraph.get_file_deps` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_ديبس_قائمة` | `importlab.graph.DependencyGraph.deps_list` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_شرينك_إلى_نود` | `importlab.graph.DependencyGraph.shrink_to_node` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_فورمات` | `importlab.graph.DependencyGraph.format` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_فولو_ملف` | `importlab.graph.DependencyGraph.follow_file` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_مرتب_ساورك_فيليس` | `importlab.graph.DependencyGraph.sorted_source_files` | دالة |
| `يمبورتلاب_جراف_ديبيندينسي_جراف_ينسبيكت_جراف` | `importlab.graph.DependencyGraph.inspect_graph` | دالة |
| `يمبورتلاب_جراف_نود_ضبط` | `importlab.graph.NodeSet` | دالة |
| `يمبورتلاب_جراف_نود_ضبط_ب` | `importlab.graph.NodeSet.pp` | دالة |
| `يمبورتلاب_جراف_يمبورت_جراف` | `importlab.graph.ImportGraph` | دالة |
| `يمبورتلاب_جراف_يمبورت_جراف_إنشاء` | `importlab.graph.ImportGraph.create` | دالة |
| `يمبورتلاب_جراف_يمبورت_جراف_جلب_ساورك_ملف_بروفينانك` | `importlab.graph.ImportGraph.get_source_file_provenance` | دالة |
| `يمبورتلاب_جراف_يمبورت_جراف_جلب_ملف_ديبس` | `importlab.graph.ImportGraph.get_file_deps` | دالة |
| `يمبورتلاب_ريسولف_بويلتين` | `importlab.resolve.Builtin` | دالة |
| `يمبورتلاب_ريسولف_جلب_ابسولوت_اسم` | `importlab.resolve.get_absolute_name` | دالة |
| `يمبورتلاب_ريسولف_ديريكت` | `importlab.resolve.Direct` | دالة |
| `يمبورتلاب_ريسولف_ريسولفيد_ملف` | `importlab.resolve.ResolvedFile` | دالة |
| `يمبورتلاب_ريسولف_ريسولفيد_ملف_هل_يكستينسيون` | `importlab.resolve.ResolvedFile.is_extension` | دالة |
| `يمبورتلاب_ريسولف_ريسولفير` | `importlab.resolve.Resolver` | دالة |
| `يمبورتلاب_ريسولف_ريسولفير_ريسولف_كل` | `importlab.resolve.Resolver.resolve_all` | دالة |
| `يمبورتلاب_ريسولف_ريسولفير_ريسولف_يمبورت` | `importlab.resolve.Resolver.resolve_import` | دالة |
| `يمبورتلاب_ريسولف_سيستيم` | `importlab.resolve.System` | دالة |
| `يمبورتلاب_ريسولف_كونفيرت_إلى_مسار` | `importlab.resolve.convert_to_path` | دالة |
| `يمبورتلاب_ريسولف_لوكال` | `importlab.resolve.Local` | دالة |
| `يمبورتلاب_ريسولف_يمبورت_استثناء` | `importlab.resolve.ImportException` | دالة |
| `يمبورتلاب_ريسولف_ينفير_مودول_اسم` | `importlab.resolve.infer_module_name` | دالة |
| `يمبورتلاب_فس_OS_ملف_سيستيم` | `importlab.fs.OSFileSystem` | دالة |
| `يمبورتلاب_فس_OS_ملف_سيستيم_اقرأ` | `importlab.fs.OSFileSystem.read` | دالة |
| `يمبورتلاب_فس_OS_ملف_سيستيم_ريفير_إلى` | `importlab.fs.OSFileSystem.refer_to` | دالة |
| `يمبورتلاب_فس_OS_ملف_سيستيم_ريلاتيف_مسار` | `importlab.fs.OSFileSystem.relative_path` | دالة |
| `يمبورتلاب_فس_OS_ملف_سيستيم_يسدير` | `importlab.fs.OSFileSystem.isdir` | دالة |
| `يمبورتلاب_فس_OS_ملف_سيستيم_يسفيل` | `importlab.fs.OSFileSystem.isfile` | دالة |
| `يمبورتلاب_فس_PYI_ملف_سيستيم` | `importlab.fs.PYIFileSystem` | دالة |
| `يمبورتلاب_فس_تار_ملف_سيستيم` | `importlab.fs.TarFileSystem` | دالة |
| `يمبورتلاب_فس_تار_ملف_سيستيم_اقرأ` | `importlab.fs.TarFileSystem.read` | دالة |
| `يمبورتلاب_فس_تار_ملف_سيستيم_اقرأ_تارفيل` | `importlab.fs.TarFileSystem.read_tarfile` | دالة |
| `يمبورتلاب_فس_تار_ملف_سيستيم_ريفير_إلى` | `importlab.fs.TarFileSystem.refer_to` | دالة |
| `يمبورتلاب_فس_تار_ملف_سيستيم_يسدير` | `importlab.fs.TarFileSystem.isdir` | دالة |
| `يمبورتلاب_فس_تار_ملف_سيستيم_يسفيل` | `importlab.fs.TarFileSystem.isfile` | دالة |
| `يمبورتلاب_فس_ريمابينج_ملف_سيستيم` | `importlab.fs.RemappingFileSystem` | دالة |
| `يمبورتلاب_فس_ريمابينج_ملف_سيستيم_اقرأ` | `importlab.fs.RemappingFileSystem.read` | دالة |
| `يمبورتلاب_فس_ريمابينج_ملف_سيستيم_ريفير_إلى` | `importlab.fs.RemappingFileSystem.refer_to` | دالة |
| `يمبورتلاب_فس_ريمابينج_ملف_سيستيم_طبّق_مسار` | `importlab.fs.RemappingFileSystem.map_path` | دالة |
| `يمبورتلاب_فس_ريمابينج_ملف_سيستيم_يسدير` | `importlab.fs.RemappingFileSystem.isdir` | دالة |
| `يمبورتلاب_فس_ريمابينج_ملف_سيستيم_يسفيل` | `importlab.fs.RemappingFileSystem.isfile` | دالة |
| `يمبورتلاب_فس_ستوريد_ملف_سيستيم` | `importlab.fs.StoredFileSystem` | دالة |
| `يمبورتلاب_فس_ستوريد_ملف_سيستيم_اقرأ` | `importlab.fs.StoredFileSystem.read` | دالة |
| `يمبورتلاب_فس_ستوريد_ملف_سيستيم_ريفير_إلى` | `importlab.fs.StoredFileSystem.refer_to` | دالة |
| `يمبورتلاب_فس_ستوريد_ملف_سيستيم_يسدير` | `importlab.fs.StoredFileSystem.isdir` | دالة |
| `يمبورتلاب_فس_ستوريد_ملف_سيستيم_يسفيل` | `importlab.fs.StoredFileSystem.isfile` | دالة |
| `يمبورتلاب_فس_مسار` | `importlab.fs.Path` | دالة |
| `يمبورتلاب_فس_مسار_أضف_فس` | `importlab.fs.Path.add_fs` | دالة |
| `يمبورتلاب_فس_مسار_أضف_مسار` | `importlab.fs.Path.add_path` | دالة |
| `يمبورتلاب_فس_ملف_سيستيم` | `importlab.fs.FileSystem` | دالة |
| `يمبورتلاب_فس_ملف_سيستيم_اقرأ` | `importlab.fs.FileSystem.read` | دالة |
| `يمبورتلاب_فس_ملف_سيستيم_خطأ` | `importlab.fs.FileSystemError` | دالة |
| `يمبورتلاب_فس_ملف_سيستيم_ريفير_إلى` | `importlab.fs.FileSystem.refer_to` | دالة |
| `يمبورتلاب_فس_ملف_سيستيم_ريلاتيف_مسار` | `importlab.fs.FileSystem.relative_path` | دالة |
| `يمبورتلاب_فس_ملف_سيستيم_يسدير` | `importlab.fs.FileSystem.isdir` | دالة |
| `يمبورتلاب_فس_ملف_سيستيم_يسفيل` | `importlab.fs.FileSystem.isfile` | دالة |
| `يمبورتلاب_فس_يكستينسيون_ريمابينج_ملف_سيستيم` | `importlab.fs.ExtensionRemappingFileSystem` | دالة |
| `يمبورتلاب_فس_يكستينسيون_ريمابينج_ملف_سيستيم_طبّق_مسار` | `importlab.fs.ExtensionRemappingFileSystem.map_path` | دالة |
| `يمبورتلاب_وتيلس_تيمبدير` | `importlab.utils.Tempdir` | دالة |
| `يمبورتلاب_وتيلس_تيمبدير_إنشاء_ديريكتوري` | `importlab.utils.Tempdir.create_directory` | دالة |
| `يمبورتلاب_وتيلس_تيمبدير_إنشاء_ملف` | `importlab.utils.Tempdir.create_file` | دالة |
| `يمبورتلاب_وتيلس_تيمبدير_احذف_ملف` | `importlab.utils.Tempdir.delete_file` | دالة |
| `يمبورتلاب_وتيلس_تيمبدير_تيردون` | `importlab.utils.Tempdir.teardown` | دالة |
| `يمبورتلاب_وتيلس_تيمبدير_سيتوب` | `importlab.utils.Tempdir.setup` | دالة |
| `يمبورتلاب_وتيلس_ستريب_سوفيكس` | `importlab.utils.strip_suffix` | دالة |
| `يمبورتلاب_وتيلس_سيتوب_تسجيل` | `importlab.utils.setup_logging` | دالة |
| `يمبورتلاب_وتيلس_شغّل_بي_ملف` | `importlab.utils.run_py_file` | دالة |
| `يمبورتلاب_وتيلس_قسّم_فيرسيون` | `importlab.utils.split_version` | دالة |
| `يمبورتلاب_وتيلس_كد` | `importlab.utils.cd` | دالة |
| `يمبورتلاب_وتيلس_كوليكت_فيليس` | `importlab.utils.collect_files` | دالة |
| `يمبورتلاب_وتيلس_ماكيديرس` | `importlab.utils.makedirs` | دالة |
| `يمبورتلاب_وتيلس_يكسباند_باثس` | `importlab.utils.expand_paths` | دالة |
| `يمبورتلاب_وتيلس_يكسباند_ساورك_فيليس` | `importlab.utils.expand_source_files` | دالة |
| `يمبورتلاب_وتيلس_يكسباند_مسار` | `importlab.utils.expand_path` | دالة |
| `يمبورتلاب_يمبورت_فيندير_اقرأ_يمبورتس` | `importlab.import_finder.read_imports` | دالة |
| `يمبورتلاب_يمبورت_فيندير_برينت_يمبورتس` | `importlab.import_finder.print_imports` | دالة |
| `يمبورتلاب_يمبورت_فيندير_جلب_يمبورتس` | `importlab.import_finder.get_imports` | دالة |
| `يمبورتلاب_يمبورت_فيندير_ريسولف_يمبورت` | `importlab.import_finder.resolve_import` | دالة |
| `يمبورتلاب_يمبورت_فيندير_هل_بويلتين` | `importlab.import_finder.is_builtin` | دالة |
| `يمبورتلاب_يمبورت_فيندير_يمبورت_فيندير` | `importlab.import_finder.ImportFinder` | دالة |
| `يمبورتلاب_يمبورت_فيندير_يمبورت_فيندير_فيسيت_يمبورت` | `importlab.import_finder.ImportFinder.visit_Import` | دالة |
| `يمبورتلاب_يمبورت_فيندير_يمبورت_فيندير_فيسيت_يمبورت_فروم` | `importlab.import_finder.ImportFinder.visit_ImportFrom` | دالة |
| `يمبورتلاب_ينفيرونمينت_إنشاء_فروم_ارجس` | `importlab.environment.create_from_args` | دالة |
| `يمبورتلاب_ينفيرونمينت_مسار_فروم_بيثونباث` | `importlab.environment.path_from_pythonpath` | دالة |
| `يمبورتلاب_ينفيرونمينت_ينفيرونمينت` | `importlab.environment.Environment` | دالة |
