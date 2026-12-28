"""The embedding model: turns text into a list of numbers that captures its meaning."""
import logging
import os
import warnings

os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
os.environ.setdefault("TQDM_DISABLE", "1")
warnings.filterwarnings("ignore")
logging.getLogger("torch.distributed.elastic.multiprocessing.redirects").setLevel(logging.ERROR)

from sentence_transformers import SentenceTransformer

from settings import EMBEDDING_MODEL


def load_model():
    try:                       # use the copy already on this computer
        return SentenceTransformer(EMBEDDING_MODEL, local_files_only=True)
    except OSError:            # first run only: download it (about 130 MB)
        return SentenceTransformer(EMBEDDING_MODEL)
