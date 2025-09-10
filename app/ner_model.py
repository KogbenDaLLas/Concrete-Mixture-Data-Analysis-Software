import torch
from transformers import BertTokenizer, BertForTokenClassification

class NERModel:
    def __init__(self, model_path):
        self.id2label = {
            0: "B-MATERIAL",
            1: "B-MATERIAL_AMOUNT",
            2: "I-MATERIAL",
            3: "I-MATERIAL_AMOUNT",
            4: "O"
        }
        self.label2id = {v: k for k, v in self.id2label.items()}
        self.tokenizer = BertTokenizer.from_pretrained('bert-base-multilingual-cased')
        self.model = BertForTokenClassification.from_pretrained(
            'bert-base-multilingual-cased',
            num_labels=len(self.id2label),
            id2label=self.id2label,
            label2id=self.label2id
        )

        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model.load_state_dict(torch.load(model_path, map_location=self.device))
        self.model.to(self.device)
        self.model.eval()

    def predict_ner(self, text):
        tokens = self.tokenizer(text, return_tensors="pt", truncation=True, padding=True).to(self.device)
        with torch.no_grad():
            outputs = self.model(**tokens)
        predictions = torch.argmax(outputs.logits, dim=-1)[0].cpu().numpy()
        input_tokens = self.tokenizer.convert_ids_to_tokens(tokens["input_ids"][0].cpu().numpy())

        entities = []
        current_entity = ""
        current_label = ""
        for token, prediction in zip(input_tokens, predictions):
            label = self.id2label[prediction]
            if token.startswith("##"):
                current_entity += token[2:]
            else:
                if current_entity:
                    entities.append((current_entity.strip(), current_label))
                current_entity = token
                current_label = label
        if current_entity:
            entities.append((current_entity.strip(), current_label))

        filtered_entities = []
        for entity, label in entities:
            if label != "O":
                if label.startswith("B-"):
                    filtered_entities.append((entity, label[2:]))
                elif label.startswith("I-") and filtered_entities:
                    last_entity, last_label = filtered_entities[-1]
                    if last_label == label[2:]:
                        filtered_entities[-1] = (f"{last_entity} {entity}", last_label)
        return filtered_entities

    def extract_materials(self, text):
        predictions = self.predict_ner(text)
        data = []
        current_material = None
        for entity, label in predictions:
            if label == "MATERIAL":
                current_material = entity
            elif label == "MATERIAL_AMOUNT" and current_material:
                data.append({
                    "Материал": current_material,
                    "Количество/Диапазон": entity
                })
                current_material = None
        return data

class PatentModel:
    def __init__(self):
        self.link = ""
        self.source = ""
        self.input_text = ""
        self.result = []
