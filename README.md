# مكتبة opentimestamps للغة APL

مكتبة opentimestamps للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `opentimestamps`.

## التثبيت

```
عمار مكتبة تحميل opentimestamps
```

أو من داخل مشروعك:

```apl
استورد opentimestamps
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `opentimestamps`، فلازم تكون متسطبة:

```
pip install opentimestamps
```

## الكلمات اللي بتضيفها

**152 عنصراً عربياً** (الدوال: 111، الثوابت: 41).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبينتيميستامبس_بيتكوين_ماك_تيميستامب_فروم_بلوك` | `opentimestamps.bitcoin.make_timestamp_from_block` | دالة |
| `وبينتيميستامبس_تيميستامب_نونك_تيميستامب` | `opentimestamps.timestamp.nonce_timestamp` | دالة |
| `وبينتيميستامبس_كاليندار_جلب_سانيتيسيد_ريسب_مسج` | `opentimestamps.calendar.get_sanitised_resp_msg` | دالة |
| `وبينتيميستامبس_كاليندار_ريموت_كاليندار` | `opentimestamps.calendar.RemoteCalendar` | دالة |
| `وبينتيميستامبس_كاليندار_ريموت_كاليندار_جلب_تيميستامب` | `opentimestamps.calendar.RemoteCalendar.get_timestamp` | دالة |
| `وبينتيميستامبس_كاليندار_ريموت_كاليندار_سوبميت` | `opentimestamps.calendar.RemoteCalendar.submit` | دالة |
| `وبينتيميستامبس_كاليندار_كوميتمينت_نوت_فاوند_خطأ` | `opentimestamps.calendar.CommitmentNotFoundError` | دالة |
| `وبينتيميستامبس_كاليندار_ورل_وهيتيليست` | `opentimestamps.calendar.UrlWhitelist` | دالة |
| `وبينتيميستامبس_كاليندار_ورل_وهيتيليست_أضف` | `opentimestamps.calendar.UrlWhitelist.add` | دالة |
| `وبينتيميستامبس_كور_باكيتستريم_باكيت_ريدير` | `opentimestamps.core.packetstream.PacketReader` | دالة |
| `وبينتيميستامبس_كور_باكيتستريم_باكيت_ريدير_اقرأ` | `opentimestamps.core.packetstream.PacketReader.read` | دالة |
| `وبينتيميستامبس_كور_باكيتستريم_باكيت_ميسينج_خطأ` | `opentimestamps.core.packetstream.PacketMissingError` | دالة |
| `وبينتيميستامبس_كور_باكيتستريم_باكيت_وريتير` | `opentimestamps.core.packetstream.PacketWriter` | دالة |
| `وبينتيميستامبس_كور_باكيتستريم_باكيت_وريتير_أغلق` | `opentimestamps.core.packetstream.PacketWriter.close` | دالة |
| `وبينتيميستامبس_كور_باكيتستريم_باكيت_وريتير_اكتب` | `opentimestamps.core.packetstream.PacketWriter.write` | دالة |
| `وبينتيميستامبس_كور_باكيتستريم_باكيت_وريتير_فلوش` | `opentimestamps.core.packetstream.PacketWriter.flush` | دالة |
| `وبينتيميستامبس_كور_باكيتستريم_باكيت_وريتير_فلوش_بيندينج` | `opentimestamps.core.packetstream.PacketWriter.flush_pending` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_تيميستامب` | `opentimestamps.core.timestamp.Timestamp` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_تيميستامب_ديسيرياليز` | `opentimestamps.core.timestamp.Timestamp.deserialize` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_تيميستامب_سيرياليز` | `opentimestamps.core.timestamp.Timestamp.serialize` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_تيميستامب_كل_اتيستاتيونس` | `opentimestamps.core.timestamp.Timestamp.all_attestations` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_تيميستامب_ميرج` | `opentimestamps.core.timestamp.Timestamp.merge` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_تيميستامب_نص_تري` | `opentimestamps.core.timestamp.Timestamp.str_tree` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف` | `opentimestamps.core.timestamp.DetachedTimestampFile` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_ديسيرياليز` | `opentimestamps.core.timestamp.DetachedTimestampFile.deserialize` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_سيرياليز` | `opentimestamps.core.timestamp.DetachedTimestampFile.serialize` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_فروم_فد` | `opentimestamps.core.timestamp.DetachedTimestampFile.from_fd` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_كات_ثين_وناري_وب` | `opentimestamps.core.timestamp.cat_then_unary_op` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_كات_شا_256` | `opentimestamps.core.timestamp.cat_sha256` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_كات_شا_256_د` | `opentimestamps.core.timestamp.cat_sha256d` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_ماك_ميركل_تري` | `opentimestamps.core.timestamp.make_merkle_tree` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_وب_ضبط` | `opentimestamps.core.timestamp.OpSet` | دالة |
| `وبينتيميستامبس_كور_تيميستامب_وب_ضبط_أضف` | `opentimestamps.core.timestamp.OpSet.add` | دالة |
| `وبينتيميستامبس_كور_جيت_جيت_تري_تيميستامبير` | `opentimestamps.core.git.GitTreeTimestamper` | دالة |
| `وبينتيميستامبس_كور_دوبياوس_نوتاري_يثيريوم_بلوك_هيدير_اتيستاتيون` | `opentimestamps.core.dubious.notary.EthereumBlockHeaderAttestation` | دالة |
| `وبينتيميستامبس_كور_دوبياوس_نوتاري_يثيريوم_بلوك_هيدير_اتيستاتيون_ديسيرياليز` | `opentimestamps.core.dubious.notary.EthereumBlockHeaderAttestation.deserialize` | دالة |
| `وبينتيميستامبس_كور_دوبياوس_نوتاري_يثيريوم_بلوك_هيدير_اتيستاتيون_فيريفي_اجينست_بلوكهيدير` | `opentimestamps.core.dubious.notary.EthereumBlockHeaderAttestation.verify_against_blockheader` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_باد_ماجيك_خطأ` | `opentimestamps.core.serialize.BadMagicError` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_بايتات_ديسيرياليزاتيون_كونتيكست` | `opentimestamps.core.serialize.BytesDeserializationContext` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_بايتات_سيرياليزاتيون_كونتيكست` | `opentimestamps.core.serialize.BytesSerializationContext` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_بايتات_سيرياليزاتيون_كونتيكست_جيتبيتيس` | `opentimestamps.core.serialize.BytesSerializationContext.getbytes` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست` | `opentimestamps.core.serialize.StreamDeserializationContext` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اسيرت_ماجيك` | `opentimestamps.core.serialize.StreamDeserializationContext.assert_magic` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اسيرت_يوف` | `opentimestamps.core.serialize.StreamDeserializationContext.assert_eof` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اقرأ_بايتات` | `opentimestamps.core.serialize.StreamDeserializationContext.read_bytes` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اقرأ_فاربيتيس` | `opentimestamps.core.serialize.StreamDeserializationContext.read_varbytes` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اقرأ_فاروينت` | `opentimestamps.core.serialize.StreamDeserializationContext.read_varuint` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اقرأ_منطقي` | `opentimestamps.core.serialize.StreamDeserializationContext.read_bool` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_اقرأ_وينت_8` | `opentimestamps.core.serialize.StreamDeserializationContext.read_uint8` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_فد_اقرأ` | `opentimestamps.core.serialize.StreamDeserializationContext.fd_read` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست` | `opentimestamps.core.serialize.StreamSerializationContext` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست_اكتب_بايتات` | `opentimestamps.core.serialize.StreamSerializationContext.write_bytes` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست_اكتب_فاربيتيس` | `opentimestamps.core.serialize.StreamSerializationContext.write_varbytes` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست_اكتب_فاروينت` | `opentimestamps.core.serialize.StreamSerializationContext.write_varuint` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست_اكتب_منطقي` | `opentimestamps.core.serialize.StreamSerializationContext.write_bool` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_سيرياليزاتيون_كونتيكست_اكتب_وينت_8` | `opentimestamps.core.serialize.StreamSerializationContext.write_uint8` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ترونكاتيون_خطأ` | `opentimestamps.core.serialize.TruncationError` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_تريلينج_جارباج_خطأ` | `opentimestamps.core.serialize.TrailingGarbageError` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_خطأ` | `opentimestamps.core.serialize.DeserializationError` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست` | `opentimestamps.core.serialize.DeserializationContext` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اسيرت_ماجيك` | `opentimestamps.core.serialize.DeserializationContext.assert_magic` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اسيرت_يوف` | `opentimestamps.core.serialize.DeserializationContext.assert_eof` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اقرأ_بايتات` | `opentimestamps.core.serialize.DeserializationContext.read_bytes` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اقرأ_فاربيتيس` | `opentimestamps.core.serialize.DeserializationContext.read_varbytes` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اقرأ_فاروينت` | `opentimestamps.core.serialize.DeserializationContext.read_varuint` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ديسيرياليزاتيون_كونتيكست_اقرأ_منطقي` | `opentimestamps.core.serialize.DeserializationContext.read_bool` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ريكورسيون_حد_خطأ` | `opentimestamps.core.serialize.RecursionLimitError` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_سيرياليزاتيون_كونتيكست` | `opentimestamps.core.serialize.SerializationContext` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_سيرياليزاتيون_كونتيكست_اكتب_بايتات` | `opentimestamps.core.serialize.SerializationContext.write_bytes` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_سيرياليزاتيون_كونتيكست_اكتب_فاربيتيس` | `opentimestamps.core.serialize.SerializationContext.write_varbytes` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_سيرياليزاتيون_كونتيكست_اكتب_فاروينت` | `opentimestamps.core.serialize.SerializationContext.write_varuint` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_سيرياليزاتيون_كونتيكست_اكتب_منطقي` | `opentimestamps.core.serialize.SerializationContext.write_bool` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_سيرياليزير_قيمة_خطأ` | `opentimestamps.core.serialize.SerializerValueError` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_سيرياليزير_نوع_خطأ` | `opentimestamps.core.serialize.SerializerTypeError` | دالة |
| `وبينتيميستامبس_كور_سيرياليز_ونسوبورتيد_ماجور_فيرسيون` | `opentimestamps.core.serialize.UnsupportedMajorVersion` | دالة |
| `وبينتيميستامبس_كور_نوتاري_بيتكوين_بلوك_هيدير_اتيستاتيون` | `opentimestamps.core.notary.BitcoinBlockHeaderAttestation` | دالة |
| `وبينتيميستامبس_كور_نوتاري_بيتكوين_بلوك_هيدير_اتيستاتيون_ديسيرياليز` | `opentimestamps.core.notary.BitcoinBlockHeaderAttestation.deserialize` | دالة |
| `وبينتيميستامبس_كور_نوتاري_بيتكوين_بلوك_هيدير_اتيستاتيون_فيريفي_اجينست_بلوكهيدير` | `opentimestamps.core.notary.BitcoinBlockHeaderAttestation.verify_against_blockheader` | دالة |
| `وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون` | `opentimestamps.core.notary.PendingAttestation` | دالة |
| `وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون_تشيك_وري` | `opentimestamps.core.notary.PendingAttestation.check_uri` | دالة |
| `وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون_ديسيرياليز` | `opentimestamps.core.notary.PendingAttestation.deserialize` | دالة |
| `وبينتيميستامبس_كور_نوتاري_فيريفيكاتيون_خطأ` | `opentimestamps.core.notary.VerificationError` | دالة |
| `وبينتيميستامبس_كور_نوتاري_ليتيكوين_بلوك_هيدير_اتيستاتيون` | `opentimestamps.core.notary.LitecoinBlockHeaderAttestation` | دالة |
| `وبينتيميستامبس_كور_نوتاري_ليتيكوين_بلوك_هيدير_اتيستاتيون_ديسيرياليز` | `opentimestamps.core.notary.LitecoinBlockHeaderAttestation.deserialize` | دالة |
| `وبينتيميستامبس_كور_نوتاري_ليتيكوين_بلوك_هيدير_اتيستاتيون_فيريفي_اجينست_بلوكهيدير` | `opentimestamps.core.notary.LitecoinBlockHeaderAttestation.verify_against_blockheader` | دالة |
| `وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون` | `opentimestamps.core.notary.TimeAttestation` | دالة |
| `وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون_ديسيرياليز` | `opentimestamps.core.notary.TimeAttestation.deserialize` | دالة |
| `وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون_سيرياليز` | `opentimestamps.core.notary.TimeAttestation.serialize` | دالة |
| `وبينتيميستامبس_كور_نوتاري_ونكنون_اتيستاتيون` | `opentimestamps.core.notary.UnknownAttestation` | دالة |
| `وبينتيميستامبس_كور_وب_بيناري_وب` | `opentimestamps.core.op.BinaryOp` | دالة |
| `وبينتيميستامبس_كور_وب_بيناري_وب_ديسيرياليز_فروم_تاج` | `opentimestamps.core.op.BinaryOp.deserialize_from_tag` | دالة |
| `وبينتيميستامبس_كور_وب_بيناري_وب_سيرياليز` | `opentimestamps.core.op.BinaryOp.serialize` | دالة |
| `وبينتيميستامبس_كور_وب_كريبت_وب` | `opentimestamps.core.op.CryptOp` | دالة |
| `وبينتيميستامبس_كور_وب_كريبت_وب_هاش_فد` | `opentimestamps.core.op.CryptOp.hash_fd` | دالة |
| `وبينتيميستامبس_كور_وب_مسج_قيمة_خطأ` | `opentimestamps.core.op.MsgValueError` | دالة |
| `وبينتيميستامبس_كور_وب_وب` | `opentimestamps.core.op.Op` | دالة |
| `وبينتيميستامبس_كور_وب_وب_SHA_1` | `opentimestamps.core.op.OpSHA1` | دالة |
| `وبينتيميستامبس_كور_وب_وب_SHA_256` | `opentimestamps.core.op.OpSHA256` | دالة |
| `وبينتيميستامبس_كور_وب_وب_ألحق` | `opentimestamps.core.op.OpAppend` | دالة |
| `وبينتيميستامبس_كور_وب_وب_ارج_قيمة_خطأ` | `opentimestamps.core.op.OpArgValueError` | دالة |
| `وبينتيميستامبس_كور_وب_وب_اعكس` | `opentimestamps.core.op.OpReverse` | دالة |
| `وبينتيميستامبس_كور_وب_وب_بريبيند` | `opentimestamps.core.op.OpPrepend` | دالة |
| `وبينتيميستامبس_كور_وب_وب_ديسيرياليز` | `opentimestamps.core.op.Op.deserialize` | دالة |
| `وبينتيميستامبس_كور_وب_وب_ديسيرياليز_فروم_تاج` | `opentimestamps.core.op.Op.deserialize_from_tag` | دالة |
| `وبينتيميستامبس_كور_وب_وب_ريبيمد_160` | `opentimestamps.core.op.OpRIPEMD160` | دالة |
| `وبينتيميستامبس_كور_وب_وب_سيرياليز` | `opentimestamps.core.op.Op.serialize` | دالة |
| `وبينتيميستامبس_كور_وب_وب_كيكاك_256` | `opentimestamps.core.op.OpKECCAK256` | دالة |
| `وبينتيميستامبس_كور_وب_وب_هيكسليفي` | `opentimestamps.core.op.OpHexlify` | دالة |
| `وبينتيميستامبس_كور_وب_وناري_وب` | `opentimestamps.core.op.UnaryOp` | دالة |
| `وبينتيميستامبس_كور_وب_وناري_وب_ديسيرياليز_فروم_تاج` | `opentimestamps.core.op.UnaryOp.deserialize_from_tag` | دالة |
| `وبينتيميستامبس_كور_وب_وناري_وب_سيرياليز` | `opentimestamps.core.op.UnaryOp.serialize` | دالة |
| `وبينتيميستامبس_كاليندار_MAX_ريسبونس_طول` | `opentimestamps.calendar.MAX_RESPONSE_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_MAJOR_فيرسيون` | `opentimestamps.core.timestamp.DetachedTimestampFile.MAJOR_VERSION` | ثابت |
| `وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_MAX_FILE_ديجيست_طول` | `opentimestamps.core.timestamp.DetachedTimestampFile.MAX_FILE_DIGEST_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_MIN_FILE_ديجيست_طول` | `opentimestamps.core.timestamp.DetachedTimestampFile.MIN_FILE_DIGEST_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_تيميستامب_ديتاتشيد_تيميستامب_ملف_هيدير_MAGIC` | `opentimestamps.core.timestamp.DetachedTimestampFile.HEADER_MAGIC` | ثابت |
| `وبينتيميستامبس_كور_دوبياوس_نوتاري_يثيريوم_بلوك_هيدير_اتيستاتيون_TAG` | `opentimestamps.core.dubious.notary.EthereumBlockHeaderAttestation.TAG` | ثابت |
| `وبينتيميستامبس_كور_سيرياليز_تدفق_ديسيرياليزاتيون_كونتيكست_MAX_فاروينت_BYTES` | `opentimestamps.core.serialize.StreamDeserializationContext.MAX_VARUINT_BYTES` | ثابت |
| `وبينتيميستامبس_كور_نوتاري_بيتكوين_بلوك_هيدير_اتيستاتيون_TAG` | `opentimestamps.core.notary.BitcoinBlockHeaderAttestation.TAG` | ثابت |
| `وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون_MAX_URI_طول` | `opentimestamps.core.notary.PendingAttestation.MAX_URI_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون_TAG` | `opentimestamps.core.notary.PendingAttestation.TAG` | ثابت |
| `وبينتيميستامبس_كور_نوتاري_بيندينج_اتيستاتيون_الويد_URI_CHARS` | `opentimestamps.core.notary.PendingAttestation.ALLOWED_URI_CHARS` | ثابت |
| `وبينتيميستامبس_كور_نوتاري_ليتيكوين_بلوك_هيدير_اتيستاتيون_TAG` | `opentimestamps.core.notary.LitecoinBlockHeaderAttestation.TAG` | ثابت |
| `وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون_MAX_بيلود_SIZE` | `opentimestamps.core.notary.TimeAttestation.MAX_PAYLOAD_SIZE` | ثابت |
| `وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون_MAX_هيغت` | `opentimestamps.core.notary.TimeAttestation.MAX_HEIGHT` | ثابت |
| `وبينتيميستامبس_كور_نوتاري_وقت_اتيستاتيون_TAG_SIZE` | `opentimestamps.core.notary.TimeAttestation.TAG_SIZE` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_MAX_MSG_طول` | `opentimestamps.core.op.Op.MAX_MSG_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_MAX_نتيجة_طول` | `opentimestamps.core.op.Op.MAX_RESULT_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_SHA_1_TAG` | `opentimestamps.core.op.OpSHA1.TAG` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_SHA_1_TAG_NAME` | `opentimestamps.core.op.OpSHA1.TAG_NAME` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_SHA_1_ديجيست_طول` | `opentimestamps.core.op.OpSHA1.DIGEST_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_SHA_1_هاشليب_NAME` | `opentimestamps.core.op.OpSHA1.HASHLIB_NAME` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_SHA_256_TAG` | `opentimestamps.core.op.OpSHA256.TAG` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_SHA_256_TAG_NAME` | `opentimestamps.core.op.OpSHA256.TAG_NAME` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_SHA_256_ديجيست_طول` | `opentimestamps.core.op.OpSHA256.DIGEST_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_SHA_256_هاشليب_NAME` | `opentimestamps.core.op.OpSHA256.HASHLIB_NAME` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_ألحق_TAG` | `opentimestamps.core.op.OpAppend.TAG` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_ألحق_TAG_NAME` | `opentimestamps.core.op.OpAppend.TAG_NAME` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_اعكس_TAG` | `opentimestamps.core.op.OpReverse.TAG` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_اعكس_TAG_NAME` | `opentimestamps.core.op.OpReverse.TAG_NAME` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_بريبيند_TAG` | `opentimestamps.core.op.OpPrepend.TAG` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_بريبيند_TAG_NAME` | `opentimestamps.core.op.OpPrepend.TAG_NAME` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_ريبيمد_160_TAG` | `opentimestamps.core.op.OpRIPEMD160.TAG` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_ريبيمد_160_TAG_NAME` | `opentimestamps.core.op.OpRIPEMD160.TAG_NAME` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_ريبيمد_160_ديجيست_طول` | `opentimestamps.core.op.OpRIPEMD160.DIGEST_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_ريبيمد_160_هاشليب_NAME` | `opentimestamps.core.op.OpRIPEMD160.HASHLIB_NAME` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_كيكاك_256_TAG` | `opentimestamps.core.op.OpKECCAK256.TAG` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_كيكاك_256_TAG_NAME` | `opentimestamps.core.op.OpKECCAK256.TAG_NAME` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_كيكاك_256_ديجيست_طول` | `opentimestamps.core.op.OpKECCAK256.DIGEST_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_هيكسليفي_MAX_MSG_طول` | `opentimestamps.core.op.OpHexlify.MAX_MSG_LENGTH` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_هيكسليفي_TAG` | `opentimestamps.core.op.OpHexlify.TAG` | ثابت |
| `وبينتيميستامبس_كور_وب_وب_هيكسليفي_TAG_NAME` | `opentimestamps.core.op.OpHexlify.TAG_NAME` | ثابت |
