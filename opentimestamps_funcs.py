"""مولّد تلقائياً — مكتبة opentimestamps لـ APL.

مكتبة opentimestamps للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opentimestamps، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENTIMESTAMPS_FUNCS = {
    "وبينتيميستامبس_بيتكوين_ماك_تيميستامب_فروم_بلوك": "opentimestamps.bitcoin.make_timestamp_from_block",
    "وبينتيميستامبس_تيميستامب_نونك_تيميستامب": "opentimestamps.timestamp.nonce_timestamp",
    "وبينتيميستامبس_كاليندار_جلب_سانيتيسيد_ريسب_مسج": "opentimestamps.calendar.get_sanitised_resp_msg",
    "وبينتيميستامبس_كاليندار_ريموت_كاليندار": "opentimestamps.calendar.RemoteCalendar",
    "وبينتيميستامبس_كاليندار_ريموت_كاليندار_جلب_تيميستامب": "opentimestamps.calendar.RemoteCalendar.get_timestamp",
    "وبينتيميستامبس_كاليندار_ريموت_كاليندار_سوبميت": "opentimestamps.calendar.RemoteCalendar.submit",
    "وبينتيميستامبس_كاليندار_كوميتمينت_نوت_فاوند_خطأ": "opentimestamps.calendar.CommitmentNotFoundError",
    "وبينتيميستامبس_كاليندار_ورل_وهيتيليست": "opentimestamps.calendar.UrlWhitelist",
    "وبينتيميستامبس_كاليندار_ورل_وهيتيليست_أضف": "opentimestamps.calendar.UrlWhitelist.add",
    "وبينتيميستامبس_كور_باكيتستريم_باكيت_ريدير": "opentimestamps.core.packetstream.PacketReader",
    "وبينتيميستامبس_كور_باكيتستريم_باكيت_ريدير_اقرأ": "opentimestamps.core.packetstream.PacketReader.read",
    "وبينتيميستامبس_كور_باكيتستريم_باكيت_ميسينج_خطأ": "opentimestamps.core.packetstream.PacketMissingError",
    "وبينتيميستامبس_كور_باكيتستريم_باكيت_وريتير": "opentimestamps.core.packetstream.PacketWriter",
    "وبينتيميستامبس_كور_باكيتستريم_باكيت_وريتير_أغلق": "opentimestamps.core.packetstream.PacketWriter.close",
    "وبينتيميستامبس_كور_باكيتستريم_باكيت_وريتير_اكتب": "opentimestamps.core.packetstream.PacketWriter.write",
    "وبينتيميستامبس_كور_باكيتستريم_باكيت_وريتير_فلوش": "opentimestamps.core.packetstream.PacketWriter.flush",
    "وبينتيميستامبس_كور_باكيتستريم_باكيت_وريتير_فلوش_بيندينج": "opentimestamps.core.packetstream.PacketWriter.flush_pending",
    "وبينتيميستامبس_كور_تيميستامب_تيميستامب": "opentimestamps.core.timestamp.Timestamp",
    "وبينتيميستامبس_كور_تيميستامب_تيميستامب_ديسيرياليز": "opentimestamps.core.timestamp.Timestamp.deserialize",
    "وبينتيميستامبس_كور_تيميستامب_تيميستامب_سيرياليز": "opentimestamps.core.timestamp.Timestamp.serialize",
    "وبينتيميستامبس_كور_تيميستامب_تيميستامب_كل_اتيستاتيونس": "opentimestamps.core.timestamp.Timestamp.all_attestations",
    "وبينتيميستامبس_كور_تيميستامب_تيميستامب_ميرج": "opentimestamps.core.timestamp.Timestamp.merge",
    "وبينتيميستامبس_كور_تيميستامب_تيميستامب_نص_تري": "opentimestamps.core.timestamp.Timestamp.str_tree",
    "وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف": "opentimestamps.core.timestamp.DetachedTimestampFile",
    "وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_ديسيرياليز": "opentimestamps.core.timestamp.DetachedTimestampFile.deserialize",
    "وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_سيرياليز": "opentimestamps.core.timestamp.DetachedTimestampFile.serialize",
    "وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_فروم_فد": "opentimestamps.core.timestamp.DetachedTimestampFile.from_fd",
    "وبينتيميستامبس_كور_تيميستامب_كات_ثين_وناري_وب": "opentimestamps.core.timestamp.cat_then_unary_op",
    "وبينتيميستامبس_كور_تيميستامب_كات_شا_256": "opentimestamps.core.timestamp.cat_sha256",
    "وبينتيميستامبس_كور_تيميستامب_كات_شا_256_د": "opentimestamps.core.timestamp.cat_sha256d",
    "وبينتيميستامبس_كور_تيميستامب_ماك_ميركل_تري": "opentimestamps.core.timestamp.make_merkle_tree",
    "وبينتيميستامبس_كور_تيميستامب_وب_ضبط": "opentimestamps.core.timestamp.OpSet",
    "وبينتيميستامبس_كور_تيميستامب_وب_ضبط_أضف": "opentimestamps.core.timestamp.OpSet.add",
    "وبينتيميستامبس_كور_جيت_جيت_تري_تيميستامبير": "opentimestamps.core.git.GitTreeTimestamper",
    "وبينتيميستامبس_كور_دوبياوس_نوتاري_يثيريوم_بلوك_هيدير_اتيستاتيون": "opentimestamps.core.dubious.notary.EthereumBlockHeaderAttestation",
    "وبينتيميستامبس_كور_دوبياوس_نوتاري_يثيريوم_بلوك_هيدير_اتيستاتيون_ديسيرياليز": "opentimestamps.core.dubious.notary.EthereumBlockHeaderAttestation.deserialize",
    "وبينتيميستامبس_كور_دوبياوس_نوتاري_يثيريوم_بلوك_هيدير_اتيستاتيون_فيريفي_اجينست_بلوكهيدير": "opentimestamps.core.dubious.notary.EthereumBlockHeaderAttestation.verify_against_blockheader",
    "وبينتيميستامبس_كور_سيرياليز_باد_ماجيك_خطأ": "opentimestamps.core.serialize.BadMagicError",
    "وبينتيميستامبس_كور_سيرياليز_بايتات_ديسيرياليزاتيون_كونتيكست": "opentimestamps.core.serialize.BytesDeserializationContext",
    "وبينتيميستامبس_كور_سيرياليز_بايتات_سيرياليزاتيون_كونتيكست": "opentimestamps.core.serialize.BytesSerializationContext",
    "وبينتيميستامبس_كور_سيرياليز_بايتات_سيرياليزاتيون_كونتيكست_جيتبيتيس": "opentimestamps.core.serialize.BytesSerializationContext.getbytes",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست": "opentimestamps.core.serialize.StreamDeserializationContext",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اسيرت_ماجيك": "opentimestamps.core.serialize.StreamDeserializationContext.assert_magic",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اسيرت_يوف": "opentimestamps.core.serialize.StreamDeserializationContext.assert_eof",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اقرأ_بايتات": "opentimestamps.core.serialize.StreamDeserializationContext.read_bytes",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اقرأ_فاربيتيس": "opentimestamps.core.serialize.StreamDeserializationContext.read_varbytes",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اقرأ_فاروينت": "opentimestamps.core.serialize.StreamDeserializationContext.read_varuint",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اقرأ_منطقي": "opentimestamps.core.serialize.StreamDeserializationContext.read_bool",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اقرأ_وينت_8": "opentimestamps.core.serialize.StreamDeserializationContext.read_uint8",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_فد_اقرأ": "opentimestamps.core.serialize.StreamDeserializationContext.fd_read",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست": "opentimestamps.core.serialize.StreamSerializationContext",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست_اكتب_بايتات": "opentimestamps.core.serialize.StreamSerializationContext.write_bytes",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست_اكتب_فاربيتيس": "opentimestamps.core.serialize.StreamSerializationContext.write_varbytes",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست_اكتب_فاروينت": "opentimestamps.core.serialize.StreamSerializationContext.write_varuint",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست_اكتب_منطقي": "opentimestamps.core.serialize.StreamSerializationContext.write_bool",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست_اكتب_وينت_8": "opentimestamps.core.serialize.StreamSerializationContext.write_uint8",
    "وبينتيميستامبس_كور_سيرياليز_ترونكاتيون_خطأ": "opentimestamps.core.serialize.TruncationError",
    "وبينتيميستامبس_كور_سيرياليز_تريلينج_جارباج_خطأ": "opentimestamps.core.serialize.TrailingGarbageError",
    "وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_خطأ": "opentimestamps.core.serialize.DeserializationError",
    "وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست": "opentimestamps.core.serialize.DeserializationContext",
    "وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اسيرت_ماجيك": "opentimestamps.core.serialize.DeserializationContext.assert_magic",
    "وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اسيرت_يوف": "opentimestamps.core.serialize.DeserializationContext.assert_eof",
    "وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اقرأ_بايتات": "opentimestamps.core.serialize.DeserializationContext.read_bytes",
    "وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اقرأ_فاربيتيس": "opentimestamps.core.serialize.DeserializationContext.read_varbytes",
    "وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اقرأ_فاروينت": "opentimestamps.core.serialize.DeserializationContext.read_varuint",
    "وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اقرأ_منطقي": "opentimestamps.core.serialize.DeserializationContext.read_bool",
    "وبينتيميستامبس_كور_سيرياليز_ريكورسيون_حد_خطأ": "opentimestamps.core.serialize.RecursionLimitError",
    "وبينتيميستامبس_كور_سيرياليز_سيرياليزاتيون_كونتيكست": "opentimestamps.core.serialize.SerializationContext",
    "وبينتيميستامبس_كور_سيرياليز_سيرياليزاتيون_كونتيكست_اكتب_بايتات": "opentimestamps.core.serialize.SerializationContext.write_bytes",
    "وبينتيميستامبس_كور_سيرياليز_سيرياليزاتيون_كونتيكست_اكتب_فاربيتيس": "opentimestamps.core.serialize.SerializationContext.write_varbytes",
    "وبينتيميستامبس_كور_سيرياليز_سيرياليزاتيون_كونتيكست_اكتب_فاروينت": "opentimestamps.core.serialize.SerializationContext.write_varuint",
    "وبينتيميستامبس_كور_سيرياليز_سيرياليزاتيون_كونتيكست_اكتب_منطقي": "opentimestamps.core.serialize.SerializationContext.write_bool",
    "وبينتيميستامبس_كور_سيرياليز_سيرياليزير_قيمة_خطأ": "opentimestamps.core.serialize.SerializerValueError",
    "وبينتيميستامبس_كور_سيرياليز_سيرياليزير_نوع_خطأ": "opentimestamps.core.serialize.SerializerTypeError",
    "وبينتيميستامبس_كور_سيرياليز_ونسوبورتيد_ماجور_فيرسيون": "opentimestamps.core.serialize.UnsupportedMajorVersion",
    "وبينتيميستامبس_كور_نوتاري_بيتكوين_بلوك_هيدير_اتيستاتيون": "opentimestamps.core.notary.BitcoinBlockHeaderAttestation",
    "وبينتيميستامبس_كور_نوتاري_بيتكوين_بلوك_هيدير_اتيستاتيون_ديسيرياليز": "opentimestamps.core.notary.BitcoinBlockHeaderAttestation.deserialize",
    "وبينتيميستامبس_كور_نوتاري_بيتكوين_بلوك_هيدير_اتيستاتيون_فيريفي_اجينست_بلوكهيدير": "opentimestamps.core.notary.BitcoinBlockHeaderAttestation.verify_against_blockheader",
    "وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون": "opentimestamps.core.notary.PendingAttestation",
    "وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون_تشيك_وري": "opentimestamps.core.notary.PendingAttestation.check_uri",
    "وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون_ديسيرياليز": "opentimestamps.core.notary.PendingAttestation.deserialize",
    "وبينتيميستامبس_كور_نوتاري_فيريفيكاتيون_خطأ": "opentimestamps.core.notary.VerificationError",
    "وبينتيميستامبس_كور_نوتاري_ليتيكوين_بلوك_هيدير_اتيستاتيون": "opentimestamps.core.notary.LitecoinBlockHeaderAttestation",
    "وبينتيميستامبس_كور_نوتاري_ليتيكوين_بلوك_هيدير_اتيستاتيون_ديسيرياليز": "opentimestamps.core.notary.LitecoinBlockHeaderAttestation.deserialize",
    "وبينتيميستامبس_كور_نوتاري_ليتيكوين_بلوك_هيدير_اتيستاتيون_فيريفي_اجينست_بلوكهيدير": "opentimestamps.core.notary.LitecoinBlockHeaderAttestation.verify_against_blockheader",
    "وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون": "opentimestamps.core.notary.TimeAttestation",
    "وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون_ديسيرياليز": "opentimestamps.core.notary.TimeAttestation.deserialize",
    "وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون_سيرياليز": "opentimestamps.core.notary.TimeAttestation.serialize",
    "وبينتيميستامبس_كور_نوتاري_ونكنون_اتيستاتيون": "opentimestamps.core.notary.UnknownAttestation",
    "وبينتيميستامبس_كور_وب_بيناري_وب": "opentimestamps.core.op.BinaryOp",
    "وبينتيميستامبس_كور_وب_بيناري_وب_ديسيرياليز_فروم_تاج": "opentimestamps.core.op.BinaryOp.deserialize_from_tag",
    "وبينتيميستامبس_كور_وب_بيناري_وب_سيرياليز": "opentimestamps.core.op.BinaryOp.serialize",
    "وبينتيميستامبس_كور_وب_كريبت_وب": "opentimestamps.core.op.CryptOp",
    "وبينتيميستامبس_كور_وب_كريبت_وب_هاش_فد": "opentimestamps.core.op.CryptOp.hash_fd",
    "وبينتيميستامبس_كور_وب_مسج_قيمة_خطأ": "opentimestamps.core.op.MsgValueError",
    "وبينتيميستامبس_كور_وب_وب": "opentimestamps.core.op.Op",
    "وبينتيميستامبس_كور_وب_وب_SHA_1": "opentimestamps.core.op.OpSHA1",
    "وبينتيميستامبس_كور_وب_وب_SHA_256": "opentimestamps.core.op.OpSHA256",
    "وبينتيميستامبس_كور_وب_وب_ألحق": "opentimestamps.core.op.OpAppend",
    "وبينتيميستامبس_كور_وب_وب_ارج_قيمة_خطأ": "opentimestamps.core.op.OpArgValueError",
    "وبينتيميستامبس_كور_وب_وب_اعكس": "opentimestamps.core.op.OpReverse",
    "وبينتيميستامبس_كور_وب_وب_بريبيند": "opentimestamps.core.op.OpPrepend",
    "وبينتيميستامبس_كور_وب_وب_ديسيرياليز": "opentimestamps.core.op.Op.deserialize",
    "وبينتيميستامبس_كور_وب_وب_ديسيرياليز_فروم_تاج": "opentimestamps.core.op.Op.deserialize_from_tag",
    "وبينتيميستامبس_كور_وب_وب_ريبيمد_160": "opentimestamps.core.op.OpRIPEMD160",
    "وبينتيميستامبس_كور_وب_وب_سيرياليز": "opentimestamps.core.op.Op.serialize",
    "وبينتيميستامبس_كور_وب_وب_كيكاك_256": "opentimestamps.core.op.OpKECCAK256",
    "وبينتيميستامبس_كور_وب_وب_هيكسليفي": "opentimestamps.core.op.OpHexlify",
    "وبينتيميستامبس_كور_وب_وناري_وب": "opentimestamps.core.op.UnaryOp",
    "وبينتيميستامبس_كور_وب_وناري_وب_ديسيرياليز_فروم_تاج": "opentimestamps.core.op.UnaryOp.deserialize_from_tag",
    "وبينتيميستامبس_كور_وب_وناري_وب_سيرياليز": "opentimestamps.core.op.UnaryOp.serialize",
}

OPENTIMESTAMPS_CONSTS = {
    "وبينتيميستامبس_كاليندار_MAX_ريسبونس_طول": "opentimestamps.calendar.MAX_RESPONSE_LENGTH",
    "وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_MAJOR_فيرسيون": "opentimestamps.core.timestamp.DetachedTimestampFile.MAJOR_VERSION",
    "وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_MAX_FILE_ديجيست_طول": "opentimestamps.core.timestamp.DetachedTimestampFile.MAX_FILE_DIGEST_LENGTH",
    "وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_MIN_FILE_ديجيست_طول": "opentimestamps.core.timestamp.DetachedTimestampFile.MIN_FILE_DIGEST_LENGTH",
    "وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_هيدير_MAGIC": "opentimestamps.core.timestamp.DetachedTimestampFile.HEADER_MAGIC",
    "وبينتيميستامبس_كور_دوبياوس_نوتاري_يثيريوم_بلوك_هيدير_اتيستاتيون_TAG": "opentimestamps.core.dubious.notary.EthereumBlockHeaderAttestation.TAG",
    "وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_MAX_فاروينت_BYTES": "opentimestamps.core.serialize.StreamDeserializationContext.MAX_VARUINT_BYTES",
    "وبينتيميستامبس_كور_نوتاري_بيتكوين_بلوك_هيدير_اتيستاتيون_TAG": "opentimestamps.core.notary.BitcoinBlockHeaderAttestation.TAG",
    "وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون_MAX_URI_طول": "opentimestamps.core.notary.PendingAttestation.MAX_URI_LENGTH",
    "وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون_TAG": "opentimestamps.core.notary.PendingAttestation.TAG",
    "وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون_الويد_URI_CHARS": "opentimestamps.core.notary.PendingAttestation.ALLOWED_URI_CHARS",
    "وبينتيميستامبس_كور_نوتاري_ليتيكوين_بلوك_هيدير_اتيستاتيون_TAG": "opentimestamps.core.notary.LitecoinBlockHeaderAttestation.TAG",
    "وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون_MAX_بيلود_SIZE": "opentimestamps.core.notary.TimeAttestation.MAX_PAYLOAD_SIZE",
    "وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون_MAX_هيغت": "opentimestamps.core.notary.TimeAttestation.MAX_HEIGHT",
    "وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون_TAG_SIZE": "opentimestamps.core.notary.TimeAttestation.TAG_SIZE",
    "وبينتيميستامبس_كور_وب_وب_MAX_MSG_طول": "opentimestamps.core.op.Op.MAX_MSG_LENGTH",
    "وبينتيميستامبس_كور_وب_وب_MAX_نتيجة_طول": "opentimestamps.core.op.Op.MAX_RESULT_LENGTH",
    "وبينتيميستامبس_كور_وب_وب_SHA_1_TAG": "opentimestamps.core.op.OpSHA1.TAG",
    "وبينتيميستامبس_كور_وب_وب_SHA_1_TAG_NAME": "opentimestamps.core.op.OpSHA1.TAG_NAME",
    "وبينتيميستامبس_كور_وب_وب_SHA_1_ديجيست_طول": "opentimestamps.core.op.OpSHA1.DIGEST_LENGTH",
    "وبينتيميستامبس_كور_وب_وب_SHA_1_هاشليب_NAME": "opentimestamps.core.op.OpSHA1.HASHLIB_NAME",
    "وبينتيميستامبس_كور_وب_وب_SHA_256_TAG": "opentimestamps.core.op.OpSHA256.TAG",
    "وبينتيميستامبس_كور_وب_وب_SHA_256_TAG_NAME": "opentimestamps.core.op.OpSHA256.TAG_NAME",
    "وبينتيميستامبس_كور_وب_وب_SHA_256_ديجيست_طول": "opentimestamps.core.op.OpSHA256.DIGEST_LENGTH",
    "وبينتيميستامبس_كور_وب_وب_SHA_256_هاشليب_NAME": "opentimestamps.core.op.OpSHA256.HASHLIB_NAME",
    "وبينتيميستامبس_كور_وب_وب_ألحق_TAG": "opentimestamps.core.op.OpAppend.TAG",
    "وبينتيميستامبس_كور_وب_وب_ألحق_TAG_NAME": "opentimestamps.core.op.OpAppend.TAG_NAME",
    "وبينتيميستامبس_كور_وب_وب_اعكس_TAG": "opentimestamps.core.op.OpReverse.TAG",
    "وبينتيميستامبس_كور_وب_وب_اعكس_TAG_NAME": "opentimestamps.core.op.OpReverse.TAG_NAME",
    "وبينتيميستامبس_كور_وب_وب_بريبيند_TAG": "opentimestamps.core.op.OpPrepend.TAG",
    "وبينتيميستامبس_كور_وب_وب_بريبيند_TAG_NAME": "opentimestamps.core.op.OpPrepend.TAG_NAME",
    "وبينتيميستامبس_كور_وب_وب_ريبيمد_160_TAG": "opentimestamps.core.op.OpRIPEMD160.TAG",
    "وبينتيميستامبس_كور_وب_وب_ريبيمد_160_TAG_NAME": "opentimestamps.core.op.OpRIPEMD160.TAG_NAME",
    "وبينتيميستامبس_كور_وب_وب_ريبيمد_160_ديجيست_طول": "opentimestamps.core.op.OpRIPEMD160.DIGEST_LENGTH",
    "وبينتيميستامبس_كور_وب_وب_ريبيمد_160_هاشليب_NAME": "opentimestamps.core.op.OpRIPEMD160.HASHLIB_NAME",
    "وبينتيميستامبس_كور_وب_وب_كيكاك_256_TAG": "opentimestamps.core.op.OpKECCAK256.TAG",
    "وبينتيميستامبس_كور_وب_وب_كيكاك_256_TAG_NAME": "opentimestamps.core.op.OpKECCAK256.TAG_NAME",
    "وبينتيميستامبس_كور_وب_وب_كيكاك_256_ديجيست_طول": "opentimestamps.core.op.OpKECCAK256.DIGEST_LENGTH",
    "وبينتيميستامبس_كور_وب_وب_هيكسليفي_MAX_MSG_طول": "opentimestamps.core.op.OpHexlify.MAX_MSG_LENGTH",
    "وبينتيميستامبس_كور_وب_وب_هيكسليفي_TAG": "opentimestamps.core.op.OpHexlify.TAG",
    "وبينتيميستامبس_كور_وب_وب_هيكسليفي_TAG_NAME": "opentimestamps.core.op.OpHexlify.TAG_NAME",
}

IMPORT_MODULES = ['opentimestamps', 'opentimestamps.bitcoin', 'opentimestamps.calendar', 'opentimestamps.core.dubious.notary', 'opentimestamps.core.git', 'opentimestamps.core.notary', 'opentimestamps.core.op', 'opentimestamps.core.packetstream', 'opentimestamps.core.serialize', 'opentimestamps.core.timestamp', 'opentimestamps.timestamp']
IMPORT_CHECK = r"(?<![\w.])(?:opentimestamps)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENTIMESTAMPS_HELP = [
    "# opentimestamps - مكتبة opentimestamps للغة APL",
]

_OPENTIMESTAMPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opentimestamps_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENTIMESTAMPS_CONSTS:
        return OPENTIMESTAMPS_CONSTS[word]
    if word in OPENTIMESTAMPS_FUNCS:
        return OPENTIMESTAMPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENTIMESTAMPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENTIMESTAMPS_TOKEN.sub(_opentimestamps_replace, text)
