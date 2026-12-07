"""مولّد تلقائياً — مكتبة mock_firestore لـ APL.

مكتبة mockfirestore للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mockfirestore، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOCK_FIRESTORE_FUNCS = {
    "موكفيريستور_ترانساكتيون_اكتب_نتيجة": "mockfirestore.transaction.WriteResult",
    "موكفيريستور_ترانساكتيون_ترانساكتيون": "mockfirestore.transaction.Transaction",
    "موكفيريستور_ترانساكتيون_ترانساكتيون_إنشاء": "mockfirestore.transaction.Transaction.create",
    "موكفيريستور_ترانساكتيون_ترانساكتيون_احذف": "mockfirestore.transaction.Transaction.delete",
    "موكفيريستور_ترانساكتيون_ترانساكتيون_جلب": "mockfirestore.transaction.Transaction.get",
    "موكفيريستور_ترانساكتيون_ترانساكتيون_جلب_كل": "mockfirestore.transaction.Transaction.get_all",
    "موكفيريستور_ترانساكتيون_ترانساكتيون_حدّث": "mockfirestore.transaction.Transaction.update",
    "موكفيريستور_ترانساكتيون_ترانساكتيون_ضبط": "mockfirestore.transaction.Transaction.set",
    "موكفيريستور_ترانساكتيون_ترانساكتيون_كوميت": "mockfirestore.transaction.Transaction.commit",
    "موكفيريستور_دوكومينت_دوكومينت_ريفيرينك": "mockfirestore.document.DocumentReference",
    "موكفيريستور_دوكومينت_دوكومينت_ريفيرينك_احذف": "mockfirestore.document.DocumentReference.delete",
    "موكفيريستور_دوكومينت_دوكومينت_ريفيرينك_جلب": "mockfirestore.document.DocumentReference.get",
    "موكفيريستور_دوكومينت_دوكومينت_ريفيرينك_حدّث": "mockfirestore.document.DocumentReference.update",
    "موكفيريستور_دوكومينت_دوكومينت_ريفيرينك_ضبط": "mockfirestore.document.DocumentReference.set",
    "موكفيريستور_دوكومينت_دوكومينت_ريفيرينك_كوليكتيون": "mockfirestore.document.DocumentReference.collection",
    "موكفيريستور_دوكومينت_دوكومينت_سنابشوت": "mockfirestore.document.DocumentSnapshot",
    "موكفيريستور_دوكومينت_دوكومينت_سنابشوت_إلى_قاموس": "mockfirestore.document.DocumentSnapshot.to_dict",
    "موكفيريستور_دوكومينت_دوكومينت_سنابشوت_جلب": "mockfirestore.document.DocumentSnapshot.get",
    "موكفيريستور_كلينت_موك_فيريستور": "mockfirestore.client.MockFirestore",
    "موكفيريستور_كلينت_موك_فيريستور_ترانساكتيون": "mockfirestore.client.MockFirestore.transaction",
    "موكفيريستور_كلينت_موك_فيريستور_جلب_كل": "mockfirestore.client.MockFirestore.get_all",
    "موكفيريستور_كلينت_موك_فيريستور_دوكومينت": "mockfirestore.client.MockFirestore.document",
    "موكفيريستور_كلينت_موك_فيريستور_ريسيت": "mockfirestore.client.MockFirestore.reset",
    "موكفيريستور_كلينت_موك_فيريستور_كوليكتيون": "mockfirestore.client.MockFirestore.collection",
    "موكفيريستور_كلينت_موك_فيريستور_كوليكتيونس": "mockfirestore.client.MockFirestore.collections",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك": "mockfirestore.collection.CollectionReference",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_أضف": "mockfirestore.collection.CollectionReference.add",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_بدء_بعد": "mockfirestore.collection.CollectionReference.start_after",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_بدء_عند": "mockfirestore.collection.CollectionReference.start_at",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_تدفق": "mockfirestore.collection.CollectionReference.stream",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_جلب": "mockfirestore.collection.CollectionReference.get",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_حد": "mockfirestore.collection.CollectionReference.limit",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_دوكومينت": "mockfirestore.collection.CollectionReference.document",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_قائمة_دوكومينتس": "mockfirestore.collection.CollectionReference.list_documents",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_نهاية_عند": "mockfirestore.collection.CollectionReference.end_at",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_نهاية_قبل": "mockfirestore.collection.CollectionReference.end_before",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_وردير_حسب": "mockfirestore.collection.CollectionReference.order_by",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_وفسيت": "mockfirestore.collection.CollectionReference.offset",
    "موكفيريستور_كوليكتيون_كوليكتيون_ريفيرينك_وهير": "mockfirestore.collection.CollectionReference.where",
    "موكفيريستور_كويري_كويري": "mockfirestore.query.Query",
    "موكفيريستور_كويري_كويري_بدء_بعد": "mockfirestore.query.Query.start_after",
    "موكفيريستور_كويري_كويري_بدء_عند": "mockfirestore.query.Query.start_at",
    "موكفيريستور_كويري_كويري_تدفق": "mockfirestore.query.Query.stream",
    "موكفيريستور_كويري_كويري_جلب": "mockfirestore.query.Query.get",
    "موكفيريستور_كويري_كويري_حد": "mockfirestore.query.Query.limit",
    "موكفيريستور_كويري_كويري_نهاية_عند": "mockfirestore.query.Query.end_at",
    "موكفيريستور_كويري_كويري_نهاية_قبل": "mockfirestore.query.Query.end_before",
    "موكفيريستور_كويري_كويري_وردير_حسب": "mockfirestore.query.Query.order_by",
    "موكفيريستور_كويري_كويري_وفسيت": "mockfirestore.query.Query.offset",
    "موكفيريستور_كويري_كويري_وهير": "mockfirestore.query.Query.where",
    "موكفيريستور_يكسيبتيونس_الريدي_يكسيستس": "mockfirestore.exceptions.AlreadyExists",
    "موكفيريستور_يكسيبتيونس_كلينت_خطأ": "mockfirestore.exceptions.ClientError",
    "موكفيريستور_يكسيبتيونس_كونفليكت": "mockfirestore.exceptions.Conflict",
    "موكفيريستور_يكسيبتيونس_نوت_فاوند": "mockfirestore.exceptions.NotFound",
}

MOCK_FIRESTORE_CONSTS = {
    "موكفيريستور_ترانساكتيون_MAX_محاولات": "mockfirestore.transaction.MAX_ATTEMPTS",
}

IMPORT_MODULES = ['mockfirestore', 'mockfirestore.client', 'mockfirestore.collection', 'mockfirestore.document', 'mockfirestore.exceptions', 'mockfirestore.query', 'mockfirestore.transaction']
IMPORT_CHECK = r"(?<![\w.])(?:mockfirestore)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOCK_FIRESTORE_HELP = [
    "# mock_firestore - مكتبة mockfirestore للغة APL",
]

_MOCK_FIRESTORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mock_firestore_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOCK_FIRESTORE_CONSTS:
        return MOCK_FIRESTORE_CONSTS[word]
    if word in MOCK_FIRESTORE_FUNCS:
        return MOCK_FIRESTORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOCK_FIRESTORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOCK_FIRESTORE_TOKEN.sub(_mock_firestore_replace, text)
