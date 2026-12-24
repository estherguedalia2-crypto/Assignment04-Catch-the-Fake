What happens between a person's words and a computer's reply? In the 1960s, Joseph Weizenbaum's ELIZA used scripts to guide a typed conversation. His 1966 paper “ELIZA and the Mechanics of Scripted Dialogue” describes how the program handled keywords. Its DOCTOR script could turn a remark about one's mother into a request to say more about the family.

By 2014, researchers were training pairs of neural networks to generate and evaluate samples. Ian Goodfellow and his coauthors presented “Generative Adversarial Nets” at the NIPS conference in Toronto. In their framework, a discriminator learns to distinguish real examples from generated ones. The generator learns to fool it.

The 2017 Transformer gave language researchers a way to connect words across a sentence through attention. In the authors' analysis of unscaled dot products, small softmax gradients caused the dot products to grow large. On the WMT 2014 English-to-German translation benchmark, the base Transformer achieved a higher BLEU score than the big Transformer.

Transformer models also found a role in speech recognition. OpenAI trained the original Whisper models on 640,000 hours of audio paired with text. Special tokens tell the decoder whether to transcribe speech or translate it into English.
