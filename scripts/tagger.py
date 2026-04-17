import json
import os

# دالة لقراءة قاعدة البيانات
def load_glossary():
    # نحدد مسار الملف بالنسبة لموقع السكريبت
    base_path = os.path.dirname(__file__)
    file_path = os.path.join(base_path, '../glossary/database.json')
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

# دالة استبدال الأسماء بالوسوم لحمايتها
def protect_names(text, glossary):
    for cn_name, en_name in glossary.items():
        # نضع الاسم بين أقواس مزدوجة [[ ]] ليفهم الذكاء الاصطناعي أنه وسم
        tag = f"[[{en_name}]]"
        text = text.replace(cn_name, tag)
    return text

# تجربة تشغيل السكريبت
if __name__ == "__main__":
    test_text = "دخل 林动 إلى غرفته ليرى 青檀 تتدرب."
    names = load_glossary()
    result = protect_names(test_text, names)
    print("--- النص المحمي بالوسوم ---")
    print(result)