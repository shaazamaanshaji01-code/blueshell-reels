# corp: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd159', 'hr_planner', 'B', 'veranda', 'ടീം ഔട്ടിംഗിന് ഒരേ\nസമയം എത്തണോ?', [('A', 'wide', 'ബാലാ, എല്ലാവരും പല സമയത്താണ് വരുന്നത്, അത് ക്രൂയിസിംഗിനെ ബാധിക്കുമോ?'), ('V', 'V', 'ശാന്തേ, ബോർഡിംഗ് സമയം വൈകിയാൽ ക്രൂയിസിംഗ് സമയം കുറയാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'റിപ്പോർട്ടിംഗ് സമയം കൃത്യമായി പാലിച്ച് എല്ലാവരും ഒരുമിച്ച് എത്താൻ നോക്കുക.'), ('V', 'wide', 'യാത്ര തുടങ്ങുന്ന സമയം വാട്സ്ആപ്പിൽ ചോദിച്ച് എല്ലാവരെയും അറിയിക്കുക.')],
 'റിപ്പോർട്ടിംഗ് സമയം\nകൃത്യമായി പാലിക്കുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ ക്രൂയിസിംഗ് സമയം നഷ്ടപ്പെടാതിരിക്കാൻ എല്ലാവരും ഒരുമിച്ച് എത്താൻ ശ്രദ്ധിക്കണം. റിപ്പോർട്ടിംഗ് സമയം ഗ്രൂപ്പിൽ മുൻകൂട്ടി അറിയിക്കുക. നിങ്ങളുടെ ടീം കൃത്യസമയത്ത് എത്താറുണ്ടോ?',
 cap_en='To avoid losing cruising time, ensure the entire team arrives together on time. Share the reporting time in advance. Does your team always arrive on time?',
 cap_mg='Houseboat yathrayil cruising samayam nashtappedadathirikkan ellavarum orumichu ethan shradhikkanam. Reporting samayam group-il munkootti ariyikkuka. Ningalude team krithyasamayathu etharundo?')

