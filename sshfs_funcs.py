"""مولّد تلقائياً — مكتبة sshfs لـ APL.

مكتبة sshfs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sshfs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SSHFS_FUNCS = {
    "سشفس_إعداد_بارس_إعداد": "sshfs.config.parse_config",
    "سشفس_بولس_أساس_أساس_SFTP_تشانيل_بول": "sshfs.pools.base.BaseSFTPChannelPool",
    "سشفس_بولس_أساس_أساس_SFTP_تشانيل_بول_أغلق": "sshfs.pools.base.BaseSFTPChannelPool.close",
    "سشفس_بولس_أساس_أساس_SFTP_تشانيل_بول_جلب": "sshfs.pools.base.BaseSFTPChannelPool.get",
    "سشفس_بولس_سوفت_SFTP_سوفت_تشانيل_بول": "sshfs.pools.soft.SFTPSoftChannelPool",
    "سشفس_بولس_سوفت_SFTP_سوفت_تشانيل_بول_جلب": "sshfs.pools.soft.SFTPSoftChannelPool.get",
    "سشفس_بولس_هارد_SFTP_هارد_تشانيل_بول": "sshfs.pools.hard.SFTPHardChannelPool",
    "سشفس_بولس_هارد_SFTP_هارد_تشانيل_بول_جلب": "sshfs.pools.hard.SFTPHardChannelPool.get",
    "سشفس_سبيك_SSH_ملف_سيستيم": "sshfs.spec.SSHFileSystem",
    "سشفس_سبيك_SSH_ملف_سيستيم_تشيكسوم": "sshfs.spec.SSHFileSystem.checksum",
    "سشفس_سبيك_SSH_ملف_سيستيم_جلب_سيستيم": "sshfs.spec.SSHFileSystem.get_system",
    "سشفس_سبيك_SSH_ملف_سيستيم_جلب_مابير": "sshfs.spec.SSHFileSystem.get_mapper",
    "سشفس_سبيك_SSH_ملف_سيستيم_رمدير": "sshfs.spec.SSHFileSystem.rmdir",
    "سشفس_سبيك_SSH_ملف_سيستيم_كونيكت": "sshfs.spec.SSHFileSystem.connect",
    "سشفس_سبيك_SSH_ملف_سيستيم_ماكيديرس": "sshfs.spec.SSHFileSystem.makedirs",
    "سشفس_سبيك_SSH_ملف_سيستيم_مكدير": "sshfs.spec.SSHFileSystem.mkdir",
    "سشفس_سبيك_SSH_ملف_سيستيم_موديفيد": "sshfs.spec.SSHFileSystem.modified",
    "سشفس_سبيك_SSH_ملف_سيستيم_يكسيكوت": "sshfs.spec.SSHFileSystem.execute",
    "سشفس_ملف_SSH_ملف": "sshfs.file.SSHFile",
    "سشفس_ملف_SSH_ملف_أغلق": "sshfs.file.SSHFile.close",
    "سشفس_ملف_SSH_ملف_ابحث": "sshfs.file.SSHFile.seek",
    "سشفس_ملف_SSH_ملف_اقرأ": "sshfs.file.SSHFile.read",
    "سشفس_ملف_SSH_ملف_اكتب": "sshfs.file.SSHFile.write",
    "سشفس_ملف_SSH_ملف_ترونكات": "sshfs.file.SSHFile.truncate",
    "سشفس_ملف_SSH_ملف_تيل": "sshfs.file.SSHFile.tell",
    "سشفس_ملف_SSH_ملف_ريدابل": "sshfs.file.SSHFile.readable",
    "سشفس_ملف_SSH_ملف_سيكابل": "sshfs.file.SSHFile.seekable",
    "سشفس_ملف_SSH_ملف_فسينك": "sshfs.file.SSHFile.fsync",
    "سشفس_ملف_SSH_ملف_وريتابل": "sshfs.file.SSHFile.writable",
    "سشفس_وتيلس_اس_بروجريس_هاندلير": "sshfs.utils.as_progress_handler",
    "سشفس_وتيلس_وراب_يكسيبتيونس": "sshfs.utils.wrap_exceptions",
}

SSHFS_CONSTS = {
    "سشفس_بولس_أساس_MAX_مهلة": "sshfs.pools.base.MAX_TIMEOUT",
    "سشفس_سبيك_READ_BLOCK_SIZE": "sshfs.spec.READ_BLOCK_SIZE",
    "سشفس_سبيك_WRITE_BLOCK_SIZE": "sshfs.spec.WRITE_BLOCK_SIZE",
    "سشفس_ملف_READ_BLOCK_SIZE": "sshfs.file.READ_BLOCK_SIZE",
    "سشفس_ملف_WRITE_BLOCK_SIZE": "sshfs.file.WRITE_BLOCK_SIZE",
    "سشفس_وتيلس_BASE_BLOCK_SIZE": "sshfs.utils.BASE_BLOCK_SIZE",
    "سشفس_وتيلس_READ_BLOCK_SIZE": "sshfs.utils.READ_BLOCK_SIZE",
    "سشفس_وتيلس_WRITE_BLOCK_SIZE": "sshfs.utils.WRITE_BLOCK_SIZE",
}

IMPORT_MODULES = ['sshfs', 'sshfs.config', 'sshfs.file', 'sshfs.pools.base', 'sshfs.pools.hard', 'sshfs.pools.soft', 'sshfs.spec', 'sshfs.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sshfs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SSHFS_HELP = [
    "# sshfs - مكتبة sshfs للغة APL",
]

_SSHFS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sshfs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SSHFS_CONSTS:
        return SSHFS_CONSTS[word]
    if word in SSHFS_FUNCS:
        return SSHFS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SSHFS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SSHFS_TOKEN.sub(_sshfs_replace, text)
