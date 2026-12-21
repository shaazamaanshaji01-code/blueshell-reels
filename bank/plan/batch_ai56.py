# plan: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pld278', 'nri_family', 'A', 'home', 'കായൽ യാത്രയിൽ റൂട്ട് ചോദിക്കണോ?', [('A', 'wide', 'അരുണേ, കായൽ യാത്ര പോകുമ്പോൾ റൂട്ട് മുൻകൂട്ടി ചോദിക്കണോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, റൂട്ടുകൾ ഓരോ ബോട്ടിനും ദിവസത്തിനും അനുസരിച്ച് വ്യത്യാസപ്പെടും.'), ('A', 'A', 'ഇത് എവിടെയാണ് ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'നേരത്തെ തന്നെ വാട്സാപ്പിൽ ചോദിച്ച് രേഖാമൂലം വാങ്ങി വയ്ക്കുക.'), ('V', 'V', 'അവസരങ്ങളിൽ തെറ്റ് വരാതിരിക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ ഇത് ശ്രദ്ധിക്കാം.')],
 'റൂട്ട് വിവരങ്ങൾ\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['plan'][0], theme='crm',
 cap_ml='കായൽ യാത്രയിൽ റൂട്ട് വിവരങ്ങൾ മുൻകൂട്ടി ചോദിക്കേണ്ടത് എ কেন? വാട്സാപ്പിൽ എഴുതി വാങ്ങേണ്ടതിന്റെ പ്രാധാന്യം എന്താണ്?',
 cap_en='Why should you ask for route details in advance during backwater trips? Why get it in writing?',
 cap_mg='Kayal yathrayil route விவரங்கள் munkootti chodikkendathu enthu kondu? WhatsApp-il ezhuthi vangendathu engane?')
