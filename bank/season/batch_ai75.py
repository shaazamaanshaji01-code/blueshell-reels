# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd358', 'festival_seeker', 'A', 'canal', 'വള്ളംകളി കാണാൻ പോകുമ്പോൾ ശ്രദ്ധിക്കുക', [('A', 'wide', 'സുനിലേ, വള്ളംകളി കാണാൻ പോകുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'പ്രിയേ, ആഗസ്റ്റ് മാസം രണ്ടാം ശനിയാഴ്ചയാണ് സാധാരണ നെഹ്റു ട്രോഫി വള്ളംകളി നടക്കുന്നത്.'), ('A', 'A', 'തീയതികൾ മാറാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'ചില വർഷങ്ങളിൽ തീയതികൾ മാറാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'അതുകൊണ്ട് ഔദ്യോഗിക തീയതി പരിശോധിച്ച് ഉറപ്പുവരുത്തുക.'), ('A', 'wide', 'ശരി, തീയതി നോക്കി മാത്രം പ്ലാൻ ചെയ്യാം.')],
 'വള്ളംകളി തീയതി പരിശോധിക്കുക\nകൃത്യമായ വിവരം നേടുക', topics.CTAS['season'][0], theme='new',
 cap_ml='നെഹ്റു ട്രോഫി വള്ളംകളി കാണാൻ പോകുന്നവർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യം.',
 cap_en='An important thing to know for those going to watch the Nehru Trophy Boat Race.',
 cap_mg='Nehru Trophy vallamkali kaanan pokunnavar arinjirikkanulla pradhana karyam.')

duo('snd361', 'winter_visitor', 'B', 'hotellobby', 'ക്രിസ്മസ് ന്യൂഇയർ പ്ലാൻ ഉണ്ടോ?', [('A', 'wide', 'ജെയ്സൺ, ക്രിസ്മസ് ന്യൂഇയർ സമയത്ത് ആലപ്പുഴ പോകാൻ ഉദ്ദേശിക്കുന്നുണ്ട്.'), ('V', 'V', 'നീതൂ, വളരെ നല്ല സമയമാണ്, എന്നാൽ ഇപ്പോൾ തന്നെ പ്ലാൻ ചെയ്തില്ലെങ്കിൽ ബുദ്ധിമുട്ടാകും.'), ('A', 'A', 'പെട്ടെന്ന് ബുക്ക് ചെയ്യുന്നത് കൊണ്ടുണ്ടായ ഗുണം എന്താണ്?'), ('V', 'wide', 'ഈ സമയത്ത് ആളുകൾ കൂടുതലായതിനാൽ അവസാന നിമിഷം ബോട്ട് കിട്ടാൻ പ്രയാസമാണ്.'), ('V', 'V', 'അതുകൊണ്ട് താമസിയാതെ കാര്യങ്ങൾ ചോദിച്ചുറപ്പിക്കുക.'), ('A', 'wide', 'ശരി, ഉടനെ തന്നെ വിവരങ്ങൾ തിരക്കാം.')],
 'ക്രിസ്മസ് ന്യൂഇയർ യാത്രകൾ\nഇപ്പോഴേ പ്ലാൻ ചെയ്യുക', topics.CTAS['season'][0], theme='new',
 cap_ml='ക്രിസ്മസ് ന്യൂഇയർ അവധിക്കാലത്ത് ആലപ്പുഴയിലേക്ക് പോകാൻ ഉദ്ദേശിക്കുന്നവർ.',
 cap_en='Those intending to go to Alleppey during the Christmas New Year holidays.',
 cap_mg='Christmas New Year avadhikkalathu Alleppey-ilekku pokan uddesikkunnavar.')

