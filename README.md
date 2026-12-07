# مكتبة mock_firestore للغة APL

مكتبة mockfirestore للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mockfirestore`.

## التثبيت

```
عمار مكتبة تحميل mock_firestore
```

أو من داخل مشروعك:

```apl
استورد mockfirestore
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mockfirestore`، فلازم تكون متسطبة:

```
pip install mock-firestore
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 54، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موكفيريستور_ترانساكتيون_اكتب_نتيجة` | `mockfirestore.transaction.WriteResult` | دالة |
| `موكفيريستور_ترانساكتيون_ترانساكتيون` | `mockfirestore.transaction.Transaction` | دالة |
| `موكفيريستور_ترانساكتيون_ترانساكتيون_إنشاء` | `mockfirestore.transaction.Transaction.create` | دالة |
| `موكفيريستور_ترانساكتيون_ترانساكتيون_احذف` | `mockfirestore.transaction.Transaction.delete` | دالة |
| `موكفيريستور_ترانساكتيون_ترانساكتيون_جلب` | `mockfirestore.transaction.Transaction.get` | دالة |
| `موكفيريستور_ترانساكتيون_ترانساكتيون_جلب_كل` | `mockfirestore.transaction.Transaction.get_all` | دالة |
| `موكفيريستور_ترانساكتيون_ترانساكتيون_حدّث` | `mockfirestore.transaction.Transaction.update` | دالة |
| `موكفيريستور_ترانساكتيون_ترانساكتيون_ضبط` | `mockfirestore.transaction.Transaction.set` | دالة |
| `موكفيريستور_ترانساكتيون_ترانساكتيون_كوميت` | `mockfirestore.transaction.Transaction.commit` | دالة |
| `موكفيريستور_دوكومينت_دوكومينت_ريفيرينك` | `mockfirestore.document.DocumentReference` | دالة |
| `موكفيريستور_دوكومينت_دوكومينت_ريفيرينك_احذف` | `mockfirestore.document.DocumentReference.delete` | دالة |
| `موكفيريستور_دوكومينت_دوكومينت_ريفيرينك_جلب` | `mockfirestore.document.DocumentReference.get` | دالة |
| `موكفيريستور_دوكومينت_دوكومينت_ريفيرينك_حدّث` | `mockfirestore.document.DocumentReference.update` | دالة |
| `موكفيريستور_دوكومينت_دوكومينت_ريفيرينك_ضبط` | `mockfirestore.document.DocumentReference.set` | دالة |
| `موكفيريستور_دوكومينت_دوكومينت_ريفيرينك_كوليكتيون` | `mockfirestore.document.DocumentReference.collection` | دالة |
| `موكفيريستور_دوكومينت_دوكومينت_سنابشوت` | `mockfirestore.document.DocumentSnapshot` | دالة |
| `موكفيريستور_دوكومينت_دوكومينت_سنابشوت_إلى_قاموس` | `mockfirestore.document.DocumentSnapshot.to_dict` | دالة |
| `موكفيريستور_دوكومينت_دوكومينت_سنابشوت_جلب` | `mockfirestore.document.DocumentSnapshot.get` | دالة |
| `موكفيريستور_كلينت_موك_فيريستور` | `mockfirestore.client.MockFirestore` | دالة |
| `موكفيريستور_كلينت_موك_فيريستور_ترانساكتيون` | `mockfirestore.client.MockFirestore.transaction` | دالة |
| `موكفيريستور_كلينت_موك_فيريستور_جلب_كل` | `mockfirestore.client.MockFirestore.get_all` | دالة |
| `موكفيريستور_كلينت_موك_فيريستور_دوكومينت` | `mockfirestore.client.MockFirestore.document` | دالة |
| `موكفيريستور_كلينت_موك_فيريستور_ريسيت` | `mockfirestore.client.MockFirestore.reset` | دالة |
| `موكفيريستور_كلينت_موك_فيريستور_كوليكتيون` | `mockfirestore.client.MockFirestore.collection` | دالة |
| `موكفيريستور_كلينت_موك_فيريستور_كوليكتيونس` | `mockfirestore.client.MockFirestore.collections` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك` | `mockfirestore.collection.CollectionReference` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_أضف` | `mockfirestore.collection.CollectionReference.add` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_بدء_بعد` | `mockfirestore.collection.CollectionReference.start_after` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_بدء_عند` | `mockfirestore.collection.CollectionReference.start_at` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_تدفق` | `mockfirestore.collection.CollectionReference.stream` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_جلب` | `mockfirestore.collection.CollectionReference.get` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_حد` | `mockfirestore.collection.CollectionReference.limit` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_دوكومينت` | `mockfirestore.collection.CollectionReference.document` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_قائمة_دوكومينتس` | `mockfirestore.collection.CollectionReference.list_documents` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_نهاية_عند` | `mockfirestore.collection.CollectionReference.end_at` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_نهاية_قبل` | `mockfirestore.collection.CollectionReference.end_before` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_وردير_حسب` | `mockfirestore.collection.CollectionReference.order_by` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_وفسيت` | `mockfirestore.collection.CollectionReference.offset` | دالة |
| `موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_وهير` | `mockfirestore.collection.CollectionReference.where` | دالة |
| `موكفيريستور_كويري_كويري` | `mockfirestore.query.Query` | دالة |
| `موكفيريستور_كويري_كويري_بدء_بعد` | `mockfirestore.query.Query.start_after` | دالة |
| `موكفيريستور_كويري_كويري_بدء_عند` | `mockfirestore.query.Query.start_at` | دالة |
| `موكفيريستور_كويري_كويري_تدفق` | `mockfirestore.query.Query.stream` | دالة |
| `موكفيريستور_كويري_كويري_جلب` | `mockfirestore.query.Query.get` | دالة |
| `موكفيريستور_كويري_كويري_حد` | `mockfirestore.query.Query.limit` | دالة |
| `موكفيريستور_كويري_كويري_نهاية_عند` | `mockfirestore.query.Query.end_at` | دالة |
| `موكفيريستور_كويري_كويري_نهاية_قبل` | `mockfirestore.query.Query.end_before` | دالة |
| `موكفيريستور_كويري_كويري_وردير_حسب` | `mockfirestore.query.Query.order_by` | دالة |
| `موكفيريستور_كويري_كويري_وفسيت` | `mockfirestore.query.Query.offset` | دالة |
| `موكفيريستور_كويري_كويري_وهير` | `mockfirestore.query.Query.where` | دالة |
| `موكفيريستور_يكسيبتيونس_الريدي_يكسيستس` | `mockfirestore.exceptions.AlreadyExists` | دالة |
| `موكفيريستور_يكسيبتيونس_كلينت_خطأ` | `mockfirestore.exceptions.ClientError` | دالة |
| `موكفيريستور_يكسيبتيونس_كونفليكت` | `mockfirestore.exceptions.Conflict` | دالة |
| `موكفيريستور_يكسيبتيونس_نوت_فاوند` | `mockfirestore.exceptions.NotFound` | دالة |
| `موكفيريستور_ترانساكتيون_MAX_محاولات` | `mockfirestore.transaction.MAX_ATTEMPTS` | ثابت |
