from pathlib import Path

from PIL import Image

import torch
from torchvision import transforms


DEVICE = (
    "cuda"
    if torch.cuda.is_available()
    else "mps"
    if torch.backends.mps.is_available()
    else "cpu"
)

BOT_ROOT = Path(__file__).resolve().parent
MODEL_PATH = BOT_ROOT / "recycling.pth"

modeldamage = torch.load(MODEL_PATH, map_location=torch.device("cpu"))
modeldamage.to(DEVICE)
modeldamage.eval()

trfs = transforms.Compose([
    transforms.Resize((256, 256)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225],
    ),
])


def defect(img):
    image = Image.open(img).convert("RGB")
    tensor = trfs(image).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        logits = modeldamage(tensor)
        probabilities = torch.softmax(logits, dim=1)
        label = int(probabilities.argmax(dim=1).item())
        confidence = float(probabilities[0, label].item())

    label_text = "Пластик" if label == 0 else "Металл"
    return f"Это похоже на {label_text}. Уверенность модели: {confidence:.1%}"
