# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd209', 'kids_small', 'A', 'veranda', 'കുട്ടികൾക്ക് ഡെക്കിൽ കളിക്കാൻ പറ്റുമോ?', [('A', 'wide', 'ബാലാ, കുട്ടികൾ മുകളിലത്തെ ഡെക്കിൽ കളിക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, ഇല്ല. ഡെക്കിലെ അതിർത്തിയോട് ചേർന്ന് കളിക്കുന്നത് പേടിയാണ്. നിങ്ങളോടൊപ്പം നിൽക്കണം.'), ('A', 'A', 'എന്തുകൊണ്ട് അത് അപകടമാണ്?'), ('V', 'wide', 'ഡെക്കിലെ ഗാപ് ക്രമാതീതമാകാൻ സാധ്യതയുണ്ട്. കുട്ടികൾ ഒറ്റയ്ക്ക് കളിക്കരുത്.'), ('V', 'V', 'കുട്ടികർക്ക് സുരക്ഷിതമായ സ്ഥലം ഡെക്ക് അല്ല, മുറിയോ വെറാൻഡയോ ആണ്. ഇത് ഓർത്ത് വെക്കുക.'), ('A', 'wide', 'ഇത് ചെയ്താൽ കുട്ടികളുടെ സുരക്ഷ ഉറപ്പാക്കാനാകും.')],
 'ഡെക്കിൽ ഒറ്റയ്ക്ക്\nകളിക്കരുത്', topics.CTAS['family'][0], theme='faq',
 cap_ml='കുട്ടികൾ ഡെക്കിൽ ഒറ്റയ്ക്ക് കളിക്കാൻ പാടില്ല. നിങ്ങളോടൊപ്പം നിൽക്കണം. നിങ്ങളുടെ കുട്ടികൾക്കും ഇത് അപേക്ഷിക്കാമോ?',
 cap_en='Kids should not play alone on the deck. Stay with them always. Does this apply to your kids?',
 cap_mg='Kuttikal deckil ottaykk kelikkaan paadilla. Ningalodoppam nilkanam. Ningalude kuttikalukkum ithu aposthikamano?')

duo('fmd210', 'joint_family', 'A', 'ferry', 'വലിയ കുടുംബത്തിന് യാത്ര സമാധാനമാക്കാൻ', [('A', 'wide', 'ടോണീ, വലിയ കുടുംബത്തിന് ഡേ ക്രൂയിസും താമസവും ഏതാണ് നല്ലത്?'), ('V', 'V', 'മീരേ, അതെല്ലാവർക്കും അനുയോജ്യമാണോ എന്ന് ചോദിക്കൂ. പ്രായമായവർക്ക് താമസം കൂടുതൽ സൗകര്യമാണ്.'), ('A', 'A', 'ഡേ ക്രൂയിസിൽ എത്ര സമയം ഉണ്ടായിരിക്കും?'), ('V', 'wide', 'സമയം ദിവസം അനുസരിച്ച് മാറാം. അതിനാൽ എഴുതി വാങ്ങുക.'), ('V', 'V', 'വലിയ കുടുംബത്തിന് എല്ലാവർക്കും പറ്റിയ ഭക്ഷണം ഉണ്ടോ എന്ന് മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഇത് ചെയ്താൽ യാത്ര സമാധാനകരമാകും, തർക്കങ്ങൾ ഇല്ല.')],
 'വലിയ കുടുംബത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='വലിയ കുടുംബ യാത്രയിൽ ഡേ ക്രൂയിസും താമസവും തിരഞ്ഞെടുക്കുമ്പോൾ സൗകര്യം പരിഗണിക്കുക. ഇത് വലിയ കുടുംബം ഉള്ളവർക്ക് അയച്ചു കൊടുക്കൂ. നിങ്ങളുടെ കുടുംബത്തിനും ഇത് അപേക്ഷിക്കാമോ?',
 cap_en='Choose day cruise or stay based on comfort for large families. Send this to someone with a joint family. Does this suit your family?',
 cap_mg='Valiya kudumba yaathrayil day cruiseum thamsavum thiranjethudukkumbol soukaryam pariganikkuk. Ith valiya kudumbam ullavarkku ayyachu kodkku. Ningalude kudumbathukku ithu aposthikamano?')

