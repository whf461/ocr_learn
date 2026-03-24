import os
import warnings

# 关闭底层冲突加速，规避算子报错
os.environ["FLAGS_use_onednn"] = "0"
os.environ["FLAGS_use_mkldnn"] = "0"
warnings.filterwarnings("ignore", category=DeprecationWarning)

from paddleocr import PaddleOCR

# 稳定版初始化
ocr = PaddleOCR(lang="ch", use_angle_cls=False)

def image_to_text(image_path):
    try:
        result = ocr.ocr(image_path)
        text_list = []
        if result and result[0]:
            for line in result[0]:
                text_list.append(line[1][0])
        return "\n".join(text_list) if text_list else "未识别到文字"
    except Exception as e:
        return f"识别失败：{str(e)}"
