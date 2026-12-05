# مكتبة sshfs للغة APL

مكتبة sshfs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sshfs`.

## التثبيت

```
عمار مكتبة تحميل sshfs
```

أو من داخل مشروعك:

```apl
استورد sshfs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sshfs`، فلازم تكون متسطبة:

```
pip install sshfs
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 31، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سشفس_إعداد_بارس_إعداد` | `sshfs.config.parse_config` | دالة |
| `سشفس_بولس_أساس_أساس_SFTP_تشانيل_بول` | `sshfs.pools.base.BaseSFTPChannelPool` | دالة |
| `سشفس_بولس_أساس_أساس_SFTP_تشانيل_بول_أغلق` | `sshfs.pools.base.BaseSFTPChannelPool.close` | دالة |
| `سشفس_بولس_أساس_أساس_SFTP_تشانيل_بول_جلب` | `sshfs.pools.base.BaseSFTPChannelPool.get` | دالة |
| `سشفس_بولس_سوفت_SFTP_سوفت_تشانيل_بول` | `sshfs.pools.soft.SFTPSoftChannelPool` | دالة |
| `سشفس_بولس_سوفت_SFTP_سوفت_تشانيل_بول_جلب` | `sshfs.pools.soft.SFTPSoftChannelPool.get` | دالة |
| `سشفس_بولس_هارد_SFTP_هارد_تشانيل_بول` | `sshfs.pools.hard.SFTPHardChannelPool` | دالة |
| `سشفس_بولس_هارد_SFTP_هارد_تشانيل_بول_جلب` | `sshfs.pools.hard.SFTPHardChannelPool.get` | دالة |
| `سشفس_سبيك_SSH_ملف_سيستيم` | `sshfs.spec.SSHFileSystem` | دالة |
| `سشفس_سبيك_SSH_ملف_سيستيم_تشيكسوم` | `sshfs.spec.SSHFileSystem.checksum` | دالة |
| `سشفس_سبيك_SSH_ملف_سيستيم_جلب_سيستيم` | `sshfs.spec.SSHFileSystem.get_system` | دالة |
| `سشفس_سبيك_SSH_ملف_سيستيم_جلب_مابير` | `sshfs.spec.SSHFileSystem.get_mapper` | دالة |
| `سشفس_سبيك_SSH_ملف_سيستيم_رمدير` | `sshfs.spec.SSHFileSystem.rmdir` | دالة |
| `سشفس_سبيك_SSH_ملف_سيستيم_كونيكت` | `sshfs.spec.SSHFileSystem.connect` | دالة |
| `سشفس_سبيك_SSH_ملف_سيستيم_ماكيديرس` | `sshfs.spec.SSHFileSystem.makedirs` | دالة |
| `سشفس_سبيك_SSH_ملف_سيستيم_مكدير` | `sshfs.spec.SSHFileSystem.mkdir` | دالة |
| `سشفس_سبيك_SSH_ملف_سيستيم_موديفيد` | `sshfs.spec.SSHFileSystem.modified` | دالة |
| `سشفس_سبيك_SSH_ملف_سيستيم_يكسيكوت` | `sshfs.spec.SSHFileSystem.execute` | دالة |
| `سشفس_ملف_SSH_ملف` | `sshfs.file.SSHFile` | دالة |
| `سشفس_ملف_SSH_ملف_أغلق` | `sshfs.file.SSHFile.close` | دالة |
| `سشفس_ملف_SSH_ملف_ابحث` | `sshfs.file.SSHFile.seek` | دالة |
| `سشفس_ملف_SSH_ملف_اقرأ` | `sshfs.file.SSHFile.read` | دالة |
| `سشفس_ملف_SSH_ملف_اكتب` | `sshfs.file.SSHFile.write` | دالة |
| `سشفس_ملف_SSH_ملف_ترونكات` | `sshfs.file.SSHFile.truncate` | دالة |
| `سشفس_ملف_SSH_ملف_تيل` | `sshfs.file.SSHFile.tell` | دالة |
| `سشفس_ملف_SSH_ملف_ريدابل` | `sshfs.file.SSHFile.readable` | دالة |
| `سشفس_ملف_SSH_ملف_سيكابل` | `sshfs.file.SSHFile.seekable` | دالة |
| `سشفس_ملف_SSH_ملف_فسينك` | `sshfs.file.SSHFile.fsync` | دالة |
| `سشفس_ملف_SSH_ملف_وريتابل` | `sshfs.file.SSHFile.writable` | دالة |
| `سشفس_وتيلس_اس_بروجريس_هاندلير` | `sshfs.utils.as_progress_handler` | دالة |
| `سشفس_وتيلس_وراب_يكسيبتيونس` | `sshfs.utils.wrap_exceptions` | دالة |
| `سشفس_بولس_أساس_MAX_مهلة` | `sshfs.pools.base.MAX_TIMEOUT` | ثابت |
| `سشفس_سبيك_READ_BLOCK_SIZE` | `sshfs.spec.READ_BLOCK_SIZE` | ثابت |
| `سشفس_سبيك_WRITE_BLOCK_SIZE` | `sshfs.spec.WRITE_BLOCK_SIZE` | ثابت |
| `سشفس_ملف_READ_BLOCK_SIZE` | `sshfs.file.READ_BLOCK_SIZE` | ثابت |
| `سشفس_ملف_WRITE_BLOCK_SIZE` | `sshfs.file.WRITE_BLOCK_SIZE` | ثابت |
| `سشفس_وتيلس_BASE_BLOCK_SIZE` | `sshfs.utils.BASE_BLOCK_SIZE` | ثابت |
| `سشفس_وتيلس_READ_BLOCK_SIZE` | `sshfs.utils.READ_BLOCK_SIZE` | ثابت |
| `سشفس_وتيلس_WRITE_BLOCK_SIZE` | `sshfs.utils.WRITE_BLOCK_SIZE` | ثابت |
