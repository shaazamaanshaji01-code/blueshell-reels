# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt296', 'special_diet', 'B', 'veranda', '3 കാര്യം: ഭക്ഷണ അലർജിയെക്കുറിച്ച്', [('A', 'wide', 'ബാലാ, ഭക്ഷണ അലർജിയുള്ളവർ ഹൗസ്ബോട്ടിൽ കയറിയാൽ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ശാന്തേ, ഒന്നാമതായി, യാത്രയ്ക്ക് മുൻപ് തന്നെ നിങ്ങളുടെ അലർജി വിവരം വ്യക്തമാക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'രണ്ടാമത്, മെനുവിൽ ഏതൊക്കെ വിഭവങ്ങളാണ് ഉൾപ്പെടുത്തിയിട്ടുള്ളത് എന്ന് ചോദിച്ചറിയുക.'), ('V', 'V', 'മൂന്നാമതായി, ഇത് വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഇനി ഞാൻ തീർച്ചയായും ഓർത്തു വെക്കാം.')],
 'അലർജി വിവരം മുൻകൂട്ടി\nപറഞ്ഞുറപ്പിക്കുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഭക്ഷണ അലർജിയുള്ളവർ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ഈ അറിവ് യാത്ര പോകുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things to keep in mind regarding food allergies before boarding an Alappuzha houseboat. Share this important tip with others.',
 cap_mg='Food allergy ullavarkku houseboat-il deshyam varathirikkan ee 3 karyangal sradhikkuka. Share with your travel group.')
