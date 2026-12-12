# check: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd112', 'far_away_booker', 'B', 'beach', 'ദൂരെ നിന്നു ബുക്ക് ചെയ്യുമ്പോൾ', [('A', 'wide', 'നിഖിലേ, ദൂരത്തെത്തുന്നവൻ, ബോട്ട് സ്ഥലം ഉറപ്പില്ല.'), ('V', 'V', 'ദിവ്യേ, അത് എങ്ങനെ അറിയാം?'), ('A', 'A', 'ബോർഡിംഗ് പോയിന്റ്, ദിവസം കോൺടാക്ട് വ്യക്തി വാട്ട്സ്ആപ്പിൽ ഉറപ്പിക്കുക.'), ('V', 'wide', 'കൃത്യമായ പോയിന്റ്, സ്മൂത്ത് യാത്ര.')],
 'ബോർഡിംഗ് സ്ഥലം ഉറപ്പാക്കൂ\nഅപ്പോൾ ആശങ്ക ഇല്ല.', topics.CTAS['check'][0], theme='crm',
 cap_ml='ദൂരെ നിന്നു ബുക്ക് ചെയ്യുമ്പോൾ ബോർഡിംഗ് പോയിന്റ് കൃത്യമായി അറിയണം. വാട്ട്സ്ആപ്പിൽ ദിവസം കോൺടാക്ട് വ്യക്തി ഉറപ്പാക്കൂ. നിങ്ങൾ ഇത് ചെയ്തു നോക്കിയോ?',
 cap_en='When booking from afar, you must know the exact boarding point. Confirm daily contact person on WhatsApp. Have you done this?',
 cap_mg='Doorath ninn booking cheyyumbo boarding point exact ariyuka. WhatsApp il daily contact person confirm cheyyuka. Ith cheythundo?')

