from paddleocr import PaddleOCR

ocr = PaddleOCR(use_textline_orientation=True, lang='ch')
img_path = './test.jpg'
result = ocr.ocr(img_path)

# 调试：打印结构以便确认（可选）
# print("result 类型:", type(result))
# if result and isinstance(result[0], dict):
#     print("字典键:", result[0].keys())

if result and isinstance(result[0], dict):
    data = result[0]
    rec_texts = data.get('rec_texts', [])
    rec_scores = data.get('rec_scores', [])
    
    if rec_texts:
        print("\n识别结果：")
        with open('result.txt', 'w', encoding='utf-8') as f:
            for text, score in zip(rec_texts, rec_scores):
                print(f"文本：{text}  置信度：{score:.4f}")
                f.write(text + '\n')
        print("\n文字已保存到 result.txt")
    else:
        print("未识别到文字（rec_texts 为空）")
else:
    print("返回结果格式异常，请检查图片或模型输出。")
    print("result 内容（前200字符）:", str(result)[:200])
