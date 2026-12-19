# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snt319', 'long_weekend', 'A', 'homestay', '3 കാര്യം: ഓണം സീസണിൽ അറിയേണ്ടത്', [('A', 'wide', 'ജോമോനേ, ഓണം സീസണിൽ ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ടീനേ, ആദ്യം തന്നെ ബോട്ട് ബുക്കിംഗ് വളരെ നേരത്തെ ചെയ്യുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'റൂട്ടും ക്രൂസിംഗ് സമയവും ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('V', 'V', 'മൂന്നാമതായി, എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാടുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ഇനി ഓർമ്മയിൽ വെക്കാം.')],
 'ഓണം യാത്ര\nസുരക്ഷിതമായി ആസൂത്രണം ചെയ്യുക', topics.CTAS['season'][1], theme='tip',
 cap_ml='ഓണം സീസണിൽ ആലപ്പുഴ യാത്ര പോകുന്നവർ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Three important things to know for those planning an Alleppey trip during the Onam season.',
 cap_mg='Onam season-il Alleppey trip pokunnavar arinjirikkaneda moonnu karyangal.')
