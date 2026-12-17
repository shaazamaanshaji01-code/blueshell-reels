# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd241', 'short_time', 'A', 'jetty', 'സമയം കുറവാണെങ്കിൽ മികച്ച റൂട്ട് ഏതാണ്?', [('A', 'wide', 'അജ്മലേ, സമയം കുറവാണെങ്കിൽ മികച്ച റൂട്ട് ഏതാണ്?'), ('V', 'V', 'ഫാത്തിമാ, ഒരു ദിവസം മാത്രം ഉള്ള യാത്രയ്ക്ക് എല്ലാം കാണാൻ പറ്റില്ല.'), ('A', 'A', 'പിന്നെ നമ്മൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'യാത്രയുടെ സമയവും കായലാണോ തോടാണോ വേണ്ടതും മുൻകൂട്ടി പറയണം.'), ('V', 'V', 'ഓരോ ബോട്ടിന്റെയും സർവീസ് സമയം മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'ഞാൻ സമയം നോക്കി അനുയോജ്യമായ റൂട്ട് തിരഞ്ഞെടുക്കാം.')],
 'സമയം നോക്കി\nറൂട്ട് തിരഞ്ഞെടുക്കുക', topics.CTAS['route'][0], theme='crm',
 cap_ml='കയ്യിൽ സമയം കുറവാണോ? ഒരു ദിവസം കൊണ്ട് എല്ലാ കാഴ്ചകളും കാണാൻ കഴിഞ്ഞെന്ന് വരില്ല. നിങ്ങളുടെ സമയത്തിന് അനുയോജ്യമായ റൂട്ട് ഏതെന്ന് മുൻകൂട്ടി ചോദിക്കുക.',
 cap_en='Short on time? You might not see everything in a single day. Ask clearly which route fits your available hours.',
 cap_mg='Samayam kuravaano? Oru divasam kondu ella kazhchakalum kaanan pattiyennu varilla. Ningalude samayathinu anuyojyamaya route ethennu munkootti chodikkuka.')
