# src/config.py (TV1 - Nguyễn Kỳ Đồng)
import os

# Thư mục gốc của dự án (tự nhận diện đúng trên cả Windows Visual Studio lẫn Linux Colab)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")
IMAGES_DIR = os.path.join(DATA_DIR, "images")
STYLES_CSV = os.path.join(DATA_DIR, "styles.csv")
USER_HISTORY_PATH = os.path.join(DATA_DIR, "user_history.json")

ARTIFACTS_DIR = os.path.join(BASE_DIR, "artifacts")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

os.makedirs(ARTIFACTS_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)

# 3 tập dữ liệu đã chia (Train 70% / Validation 15% / Test 15%)
TRAIN_META_CSV = os.path.join(ARTIFACTS_DIR, "train_meta.csv")
VAL_META_CSV   = os.path.join(ARTIFACTS_DIR, "val_meta.csv")
TEST_META_CSV  = os.path.join(ARTIFACTS_DIR, "test_meta.csv")

# Ma trận đặc trưng lưu offline
TRAIN_RESNET_NPY = os.path.join(ARTIFACTS_DIR, "X_train_resnet.npy")
VAL_RESNET_NPY   = os.path.join(ARTIFACTS_DIR, "X_val_resnet.npy")
TEST_RESNET_NPY  = os.path.join(ARTIFACTS_DIR, "X_test_resnet.npy")

TRAIN_HIST_NPY = os.path.join(ARTIFACTS_DIR, "X_train_hist.npy")
VAL_HIST_NPY   = os.path.join(ARTIFACTS_DIR, "X_val_hist.npy")
TEST_HIST_NPY  = os.path.join(ARTIFACTS_DIR, "X_test_hist.npy")

# 3 cấp mô hình lưu bằng joblib
DUMMY_MODEL_PATH    = os.path.join(ARTIFACTS_DIR, "dummy_model.joblib")
BASELINE_MODEL_PATH = os.path.join(ARTIFACTS_DIR, "baseline_model.joblib")
MAIN_MODEL_PATH     = os.path.join(ARTIFACTS_DIR, "main_resnet_knn.joblib")

# Hằng số học máy cố định để tái lập kết quả (Reproducibility)
RANDOM_STATE = 42
IMG_SIZE = (224, 224)
TRAIN_RATIO = 0.70
VAL_RATIO   = 0.15
TEST_RATIO  = 0.15
MIN_CLASS_SAMPLES = 50
MAX_SAMPLES_SUBSET = 10000  # Đổi thành None nếu chạy toàn bộ 44.441 ảnh trên Google Colab
