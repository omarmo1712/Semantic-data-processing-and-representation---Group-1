🩺 Multimodal Dermatology Chatbot (DERMOAI)

Advancing Dermatological Information with Multimodal AI

Authors:
Deekshith Jagadeesh, Lavanya Nagaraj

📌 Project Overview

This project presents a multimodal AI chatbot designed to provide safe, structured, and informational dermatology-related guidance using modern Natural Language Processing (NLP) techniques.

The system integrates image understanding, speech-to-text, and large language models to generate medical-style informational responses, while strictly avoiding diagnosis or treatment recommendations.

⚠️ Disclaimer:
This project is an informational assistant only. It is not a medical diagnostic tool and does not replace professional medical consultation.

🎯 Motivation

Skin conditions are common, and many individuals seek online information before consulting a dermatologist. However, existing online resources often suffer from:

Unstructured and hard-to-navigate information

Inconsistent or misleading content

Risk of anxiety or incorrect self-treatment

This project aims to demonstrate how multimodal NLP systems can provide clearer, safer, and more responsible dermatological information.

🧠 Core Objective

To develop a multimodal NLP-based chatbot that:

Accepts skin images as input

Supports text and voice queries

Generates cautious, medically styled informational responses

Operates within ethical and legal constraints

🏗️ System Architecture

The system follows a text-centric multimodal pipeline:

Inputs

🖼️ Skin Image

🎙️ Voice Query

⌨️ Text Query

Processing

Image → Text using BLIP

Voice → Text using Whisper

Text Reasoning & Response Generation using Qwen LLM

Output

Informational dermatology-related explanation

Non-diagnostic, non-prescriptive response

Clear professional disclaimer

🔧 Technologies Used
🔹 Image Understanding

BLIP (Bootstrapping Language-Image Pretraining)

Converts skin images into descriptive textual captions

Example: “Reddish patch with mild scaling and irregular borders”

❌ Does not diagnose or classify conditions

🔹 Speech-to-Text

Whisper

Converts spoken user queries into text

Enables accessibility and hands-free interaction

🔹 Language Model (LLM)

Qwen2.5-1.5B-Instruct

Instruction-following causal language model

Generates responses using transformer-based autoregressive language modeling

Used strictly for informational language generation

🔹 Frameworks & Tools

Python

PyTorch

Hugging Face Transformers

Streamlit (UI)

🧪 Evaluation Strategy

This project is evaluated as an NLP system, not a clinical tool.

Evaluation Focus:

Quality of image captions (descriptive accuracy)

Speech transcription correctness

Response relevance, clarity, and safety

Adherence to prompt constraints

End-to-end system stability

No clinical accuracy or diagnostic performance is claimed or evaluated.

⚖️ Ethical & Legal Considerations

The system is designed with responsible AI principles:

❌ No diagnosis or treatment recommendations

❌ No storage of personal medical data

✅ Clear disclaimers in outputs

✅ Informational use only

✅ Avoids regulated medical device classification

🚧 Limitations

Not clinically validated

Depends on image quality and lighting

Uses general-purpose vision and language models

Produces generalized informational responses

🚀 Future Enhancements

Domain-specific fine-tuning

Multi-language support

Dermatology dataset integration

Mobile deployment

Improved coverage for diverse skin tones

▶️ How to Run

Clone the repository

Install dependencies:

pip install -r requirements.txt


Run the Streamlit app:

streamlit run app.py


Upload an image and/or enter text or voice input

GPU is recommended for faster inference but not mandatory.

📄 Files in This Repository

DERMOAI.ipynb – Main implementation notebook

Skin Images/ – Sample images for testing

Advancing-Dermatological-Information-with-Multimodal-AI.pptx – Presentation slides

README.md – Project documentation

📚 Academic Context

This project was developed as part of an NLP capstone, focusing on:

Multimodal system design

Transformer-based language modeling

Prompt engineering and safety constraints

Responsible AI deployment in sensitive domains

🙏 Acknowledgements

We thank our professor Dr.Ivan Yamshchikov for his guidance and feedback throughout this project.
