"""مولّد تلقائياً — مكتبة importlab لـ APL.

مكتبة importlab للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية importlab، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMPORTLAB_FUNCS = {
    "يمبورتلاب_اوتبوت_برينت_تري": "importlab.output.print_tree",
    "يمبورتلاب_اوتبوت_برينت_توبولوجيكال_رتّب": "importlab.output.print_topological_sort",
    "يمبورتلاب_اوتبوت_برينت_ونريدابل_فيليس": "importlab.output.print_unreadable_files",
    "يمبورتلاب_اوتبوت_برينت_ونريسولفيد_ديبيندينسيس": "importlab.output.print_unresolved_dependencies",
    "يمبورتلاب_اوتبوت_فورمات_ملف_نود": "importlab.output.format_file_node",
    "يمبورتلاب_اوتبوت_فورمات_نود": "importlab.output.format_node",
    "يمبورتلاب_اوتبوت_فورماتيد_ديبس_قائمة": "importlab.output.formatted_deps_list",
    "يمبورتلاب_اوتبوت_ميب_شو_ونريدابل": "importlab.output.maybe_show_unreadable",
    "يمبورتلاب_اوتبوت_ينسبيكت_جراف": "importlab.output.inspect_graph",
    "يمبورتلاب_بارسيبي_بارس_خطأ": "importlab.parsepy.ParseError",
    "يمبورتلاب_بارسيبي_جلب_يمبورتس": "importlab.parsepy.get_imports",
    "يمبورتلاب_بارسيبي_يمبورت_ستاتيمينت": "importlab.parsepy.ImportStatement",
    "يمبورتلاب_بارسيبي_يمبورت_ستاتيمينت_هل_ريلاتيف": "importlab.parsepy.ImportStatement.is_relative",
    "يمبورتلاب_جراف_ديبيندينسي_جراف": "importlab.graph.DependencyGraph",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_أضف_ساورك_ملف": "importlab.graph.DependencyGraph.add_source_file",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_أضف_ملف": "importlab.graph.DependencyGraph.add_file",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_أضف_ملف_ريكورسيف": "importlab.graph.DependencyGraph.add_file_recursive",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_بويلد": "importlab.graph.DependencyGraph.build",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_جلب_ساورك_ملف_بروفينانك": "importlab.graph.DependencyGraph.get_source_file_provenance",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_جلب_كل_ونريسولفيد": "importlab.graph.DependencyGraph.get_all_unresolved",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_جلب_ملف_ديبس": "importlab.graph.DependencyGraph.get_file_deps",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_ديبس_قائمة": "importlab.graph.DependencyGraph.deps_list",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_شرينك_إلى_نود": "importlab.graph.DependencyGraph.shrink_to_node",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_فورمات": "importlab.graph.DependencyGraph.format",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_فولو_ملف": "importlab.graph.DependencyGraph.follow_file",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_مرتب_ساورك_فيليس": "importlab.graph.DependencyGraph.sorted_source_files",
    "يمبورتلاب_جراف_ديبيندينسي_جراف_ينسبيكت_جراف": "importlab.graph.DependencyGraph.inspect_graph",
    "يمبورتلاب_جراف_نود_ضبط": "importlab.graph.NodeSet",
    "يمبورتلاب_جراف_نود_ضبط_ب": "importlab.graph.NodeSet.pp",
    "يمبورتلاب_جراف_يمبورت_جراف": "importlab.graph.ImportGraph",
    "يمبورتلاب_جراف_يمبورت_جراف_إنشاء": "importlab.graph.ImportGraph.create",
    "يمبورتلاب_جراف_يمبورت_جراف_جلب_ساورك_ملف_بروفينانك": "importlab.graph.ImportGraph.get_source_file_provenance",
    "يمبورتلاب_جراف_يمبورت_جراف_جلب_ملف_ديبس": "importlab.graph.ImportGraph.get_file_deps",
    "يمبورتلاب_ريسولف_بويلتين": "importlab.resolve.Builtin",
    "يمبورتلاب_ريسولف_جلب_ابسولوت_اسم": "importlab.resolve.get_absolute_name",
    "يمبورتلاب_ريسولف_ديريكت": "importlab.resolve.Direct",
    "يمبورتلاب_ريسولف_ريسولفيد_ملف": "importlab.resolve.ResolvedFile",
    "يمبورتلاب_ريسولف_ريسولفيد_ملف_هل_يكستينسيون": "importlab.resolve.ResolvedFile.is_extension",
    "يمبورتلاب_ريسولف_ريسولفير": "importlab.resolve.Resolver",
    "يمبورتلاب_ريسولف_ريسولفير_ريسولف_كل": "importlab.resolve.Resolver.resolve_all",
    "يمبورتلاب_ريسولف_ريسولفير_ريسولف_يمبورت": "importlab.resolve.Resolver.resolve_import",
    "يمبورتلاب_ريسولف_سيستيم": "importlab.resolve.System",
    "يمبورتلاب_ريسولف_كونفيرت_إلى_مسار": "importlab.resolve.convert_to_path",
    "يمبورتلاب_ريسولف_لوكال": "importlab.resolve.Local",
    "يمبورتلاب_ريسولف_يمبورت_استثناء": "importlab.resolve.ImportException",
    "يمبورتلاب_ريسولف_ينفير_مودول_اسم": "importlab.resolve.infer_module_name",
    "يمبورتلاب_فس_OS_ملف_سيستيم": "importlab.fs.OSFileSystem",
    "يمبورتلاب_فس_OS_ملف_سيستيم_اقرأ": "importlab.fs.OSFileSystem.read",
    "يمبورتلاب_فس_OS_ملف_سيستيم_ريفير_إلى": "importlab.fs.OSFileSystem.refer_to",
    "يمبورتلاب_فس_OS_ملف_سيستيم_ريلاتيف_مسار": "importlab.fs.OSFileSystem.relative_path",
    "يمبورتلاب_فس_OS_ملف_سيستيم_يسدير": "importlab.fs.OSFileSystem.isdir",
    "يمبورتلاب_فس_OS_ملف_سيستيم_يسفيل": "importlab.fs.OSFileSystem.isfile",
    "يمبورتلاب_فس_PYI_ملف_سيستيم": "importlab.fs.PYIFileSystem",
    "يمبورتلاب_فس_تار_ملف_سيستيم": "importlab.fs.TarFileSystem",
    "يمبورتلاب_فس_تار_ملف_سيستيم_اقرأ": "importlab.fs.TarFileSystem.read",
    "يمبورتلاب_فس_تار_ملف_سيستيم_اقرأ_تارفيل": "importlab.fs.TarFileSystem.read_tarfile",
    "يمبورتلاب_فس_تار_ملف_سيستيم_ريفير_إلى": "importlab.fs.TarFileSystem.refer_to",
    "يمبورتلاب_فس_تار_ملف_سيستيم_يسدير": "importlab.fs.TarFileSystem.isdir",
    "يمبورتلاب_فس_تار_ملف_سيستيم_يسفيل": "importlab.fs.TarFileSystem.isfile",
    "يمبورتلاب_فس_ريمابينج_ملف_سيستيم": "importlab.fs.RemappingFileSystem",
    "يمبورتلاب_فس_ريمابينج_ملف_سيستيم_اقرأ": "importlab.fs.RemappingFileSystem.read",
    "يمبورتلاب_فس_ريمابينج_ملف_سيستيم_ريفير_إلى": "importlab.fs.RemappingFileSystem.refer_to",
    "يمبورتلاب_فس_ريمابينج_ملف_سيستيم_طبّق_مسار": "importlab.fs.RemappingFileSystem.map_path",
    "يمبورتلاب_فس_ريمابينج_ملف_سيستيم_يسدير": "importlab.fs.RemappingFileSystem.isdir",
    "يمبورتلاب_فس_ريمابينج_ملف_سيستيم_يسفيل": "importlab.fs.RemappingFileSystem.isfile",
    "يمبورتلاب_فس_ستوريد_ملف_سيستيم": "importlab.fs.StoredFileSystem",
    "يمبورتلاب_فس_ستوريد_ملف_سيستيم_اقرأ": "importlab.fs.StoredFileSystem.read",
    "يمبورتلاب_فس_ستوريد_ملف_سيستيم_ريفير_إلى": "importlab.fs.StoredFileSystem.refer_to",
    "يمبورتلاب_فس_ستوريد_ملف_سيستيم_يسدير": "importlab.fs.StoredFileSystem.isdir",
    "يمبورتلاب_فس_ستوريد_ملف_سيستيم_يسفيل": "importlab.fs.StoredFileSystem.isfile",
    "يمبورتلاب_فس_مسار": "importlab.fs.Path",
    "يمبورتلاب_فس_مسار_أضف_فس": "importlab.fs.Path.add_fs",
    "يمبورتلاب_فس_مسار_أضف_مسار": "importlab.fs.Path.add_path",
    "يمبورتلاب_فس_ملف_سيستيم": "importlab.fs.FileSystem",
    "يمبورتلاب_فس_ملف_سيستيم_اقرأ": "importlab.fs.FileSystem.read",
    "يمبورتلاب_فس_ملف_سيستيم_خطأ": "importlab.fs.FileSystemError",
    "يمبورتلاب_فس_ملف_سيستيم_ريفير_إلى": "importlab.fs.FileSystem.refer_to",
    "يمبورتلاب_فس_ملف_سيستيم_ريلاتيف_مسار": "importlab.fs.FileSystem.relative_path",
    "يمبورتلاب_فس_ملف_سيستيم_يسدير": "importlab.fs.FileSystem.isdir",
    "يمبورتلاب_فس_ملف_سيستيم_يسفيل": "importlab.fs.FileSystem.isfile",
    "يمبورتلاب_فس_يكستينسيون_ريمابينج_ملف_سيستيم": "importlab.fs.ExtensionRemappingFileSystem",
    "يمبورتلاب_فس_يكستينسيون_ريمابينج_ملف_سيستيم_طبّق_مسار": "importlab.fs.ExtensionRemappingFileSystem.map_path",
    "يمبورتلاب_وتيلس_تيمبدير": "importlab.utils.Tempdir",
    "يمبورتلاب_وتيلس_تيمبدير_إنشاء_ديريكتوري": "importlab.utils.Tempdir.create_directory",
    "يمبورتلاب_وتيلس_تيمبدير_إنشاء_ملف": "importlab.utils.Tempdir.create_file",
    "يمبورتلاب_وتيلس_تيمبدير_احذف_ملف": "importlab.utils.Tempdir.delete_file",
    "يمبورتلاب_وتيلس_تيمبدير_تيردون": "importlab.utils.Tempdir.teardown",
    "يمبورتلاب_وتيلس_تيمبدير_سيتوب": "importlab.utils.Tempdir.setup",
    "يمبورتلاب_وتيلس_ستريب_سوفيكس": "importlab.utils.strip_suffix",
    "يمبورتلاب_وتيلس_سيتوب_تسجيل": "importlab.utils.setup_logging",
    "يمبورتلاب_وتيلس_شغّل_بي_ملف": "importlab.utils.run_py_file",
    "يمبورتلاب_وتيلس_قسّم_فيرسيون": "importlab.utils.split_version",
    "يمبورتلاب_وتيلس_كد": "importlab.utils.cd",
    "يمبورتلاب_وتيلس_كوليكت_فيليس": "importlab.utils.collect_files",
    "يمبورتلاب_وتيلس_ماكيديرس": "importlab.utils.makedirs",
    "يمبورتلاب_وتيلس_يكسباند_باثس": "importlab.utils.expand_paths",
    "يمبورتلاب_وتيلس_يكسباند_ساورك_فيليس": "importlab.utils.expand_source_files",
    "يمبورتلاب_وتيلس_يكسباند_مسار": "importlab.utils.expand_path",
    "يمبورتلاب_يمبورت_فيندير_اقرأ_يمبورتس": "importlab.import_finder.read_imports",
    "يمبورتلاب_يمبورت_فيندير_برينت_يمبورتس": "importlab.import_finder.print_imports",
    "يمبورتلاب_يمبورت_فيندير_جلب_يمبورتس": "importlab.import_finder.get_imports",
    "يمبورتلاب_يمبورت_فيندير_ريسولف_يمبورت": "importlab.import_finder.resolve_import",
    "يمبورتلاب_يمبورت_فيندير_هل_بويلتين": "importlab.import_finder.is_builtin",
    "يمبورتلاب_يمبورت_فيندير_يمبورت_فيندير": "importlab.import_finder.ImportFinder",
    "يمبورتلاب_يمبورت_فيندير_يمبورت_فيندير_فيسيت_يمبورت": "importlab.import_finder.ImportFinder.visit_Import",
    "يمبورتلاب_يمبورت_فيندير_يمبورت_فيندير_فيسيت_يمبورت_فروم": "importlab.import_finder.ImportFinder.visit_ImportFrom",
    "يمبورتلاب_ينفيرونمينت_إنشاء_فروم_ارجس": "importlab.environment.create_from_args",
    "يمبورتلاب_ينفيرونمينت_مسار_فروم_بيثونباث": "importlab.environment.path_from_pythonpath",
    "يمبورتلاب_ينفيرونمينت_ينفيرونمينت": "importlab.environment.Environment",
}

IMPORTLAB_CONSTS = {
}

IMPORT_MODULES = ['importlab', 'importlab.environment', 'importlab.fs', 'importlab.graph', 'importlab.import_finder', 'importlab.output', 'importlab.parsepy', 'importlab.resolve', 'importlab.utils']
IMPORT_CHECK = r"(?<![\w.])(?:importlab)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMPORTLAB_HELP = [
    "# importlab - مكتبة importlab للغة APL",
]

_IMPORTLAB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _importlab_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMPORTLAB_CONSTS:
        return IMPORTLAB_CONSTS[word]
    if word in IMPORTLAB_FUNCS:
        return IMPORTLAB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMPORTLAB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMPORTLAB_TOKEN.sub(_importlab_replace, text)
