# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd123', 'joint_family', 'A', 'canal', 'വലിയ കുടുംബം ഒരേ ബോട്ടിൽ പോകണോ?', [('A', 'wide', 'സുനിലേ, ബെഡ്റൂം എത്ര? എല്ലാവർക്കും മതിയാകുമോ?'), ('V', 'V', 'പ്രിയേ, ആളുകൾക്ക് എളുപ്പം ചലിക്കാൻ കഴിയുമോ?'), ('A', 'A', 'ബെഡ്റൂം എണ്ണം എഴുത്തിൽ ചോദിക്കൂ.'), ('V', 'wide', 'സ്ഥലം കൂടിയാലോ, ആരം കൂടിയാലോ.')],
 'സ്ഥലം കൂടിയാലോ,\nആരം കൂടിയാലോ.', topics.CTAS['family'][0], theme='new',
 cap_ml='വലിയ കുടുംബത്തിന് ബെഡ്റൂം എണ്ണം മുൻകൂട്ടി ചോദിക്കുക. എഴുത്തിൽ ഉറപ്പിക്കുക. നിങ്ങളുടെ കുടുംബത്തിന് ഇത് മതിയാകുമോ?',
 cap_en='Ask about the number of bedrooms in advance for a large family. Confirm in writing. Is this enough for your family?',
 cap_mg='Valiya kudumbathilun bedroom ennam munakuthi chorikkuk. Ezuthil urappikkuk. Ninge kudumbathilun ithu mathiyakumo?')
