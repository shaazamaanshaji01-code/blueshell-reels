# corp: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd014', 'offsite_day', 'B', 'jetty', 'ഓഫ്\u200cസൈറ്റ് ഡേ? ഇത് മറക്കരുത്', [('A', 'wide', 'അജ്മലേ, എല്ലാവരും ഒരേ സമയം വരില്ല. ആർ ആണ് റിപ്പോർട്ട് ചെയ്യേണ്ടത്?'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാവരും ഒരേ സമയം വരുമെന്ന് കരുതിയാൽ?'), ('A', 'A', 'റിപ്പോർട്ടിംഗ് ടൈം വാട്സ്ആപ്പിൽ ക്യാപ്ഷൻ ചെയ്യൂ.'), ('V', 'wide', 'മൗത്തേ ചോദിച്ചാൽ മതിയെന്ന് കരുതിയോ?')],
 'റിപ്പോർട്ടിംഗ് ടൈം\nഎഴുത്താൽ', topics.CTAS['corp'][0], theme='new',
 cap_ml='ഓഫ്സൈറ്റ് ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ എല്ലാവരും ഒരേ സമയം വരില്ല. റിപ്പോർട്ടിംഗ് ടൈം എഴുത്താൽ വാങ്ങണം. നിങ്ങൾ റിപ്പോർട്ടിംഗ് ടൈം എഴുത്താൽ വാങ്ങിയോ?',
 cap_en='When planning an offsite day, remember not everyone arrives at the same time. Get the reporting time in writing. Did you get the reporting time in writing?',
 cap_mg='Offsite day plan cheyyum polum ellavarum ore samayam varilla. Reporting time ezuthaal vannagam. Ngingal reporting time ezuthaal vangiyo?')
