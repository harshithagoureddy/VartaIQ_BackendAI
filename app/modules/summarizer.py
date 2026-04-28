import logging
logger = logging.getLogger(__name__)

from app.services.model_loader import get_model

class Summarizer:

    def summarize(self, data):
        tokenizer, model, is_loaded = get_model()

        full_text = " ".join([item["text"] for item in data])

        try:
            if not is_loaded or model is None or tokenizer is None:
                logger.warning("Using fallback summarizer")
                return self.simple_summary(full_text)

            chunks = self.chunk_text(full_text)

            summaries = []

            for chunk in chunks:
                inputs = tokenizer(
                    chunk,
                    return_tensors="pt",
                    truncation=True,
                    max_length=4096
                )

                summary_ids = model.generate(
                    inputs["input_ids"],
                    max_length=150,
                    min_length=50,
                    num_beams=2,         
                    length_penalty=2.0
                )

                summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
                summaries.append(summary)

            return " ".join(summaries)

        except Exception as e:
            logger.error(f"Summarization error: {str(e)}")
            return self.simple_summary(full_text)

    def chunk_text(self, text, max_words=1500):   
        words = text.split()
        return [" ".join(words[i:i+max_words]) for i in range(0, len(words), max_words)]

    def simple_summary(self, text):
        sentences = text.split(".")
        return ". ".join(sentences[:3])