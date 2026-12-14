# shoot: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sht138', 'family_photos', 'A', 'jetty', '3 കാര്യം: ഫാമിലി ഫോട്ടോ എടുക്കുമ്പോൾ.', [('A', 'wide', 'അജ്മലേ, കുടുംബത്തോടൊപ്പം ഫോട്ടോ എടുക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ഫാത്തിമാ, ഡെക്കിൽ നിൽക്കുമ്പോൾ സുരക്ഷ പ്രധാനമാണ്.'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും ബോട്ടുമായി സംസാരിച്ചു ഉറപ്പാക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായി നല്ല ചിത്രങ്ങൾ സ്വന്തമാക്കൂ.')],
 'സുരക്ഷയാണ്\nഎപ്പോഴും പ്രധാനം', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='ഫാമിലി ഫോട്ടോ ഷൂട്ട് ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കുക. ഡെക്കിൽ സുരക്ഷിതമായി നിൽക്കാം. നിങ്ങളുടെ അടുത്ത യാത്ര എപ്പോഴാണ്?',
 cap_en='Remember these 3 things during a family photo shoot. Stay safe on the deck. When is your next trip?',
 cap_mg='Family photo shoot cheyyumbol 3 karyam sradhikkuka. Deck-il surakshithamaayi nilkkam. Ningalude adutha yathra eppol aanu?')

duo('shd140', 'save_the_date', 'A', 'sunset', 'സേവ് ദി ഡേറ്റ് ഷൂട്ട് റൂട്ട് മാറിയോ?', [('A', 'wide', 'ലിജോ, ഷൂട്ട് ചെയ്യുന്ന വഴി പെട്ടെന്ന് മാറിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'രശ്മീ, റൂട്ട് വിവരങ്ങൾ ദിവസത്തിനനുസരിച്ച് മാറാം.'), ('A', 'A', 'യാത്രാപദ്ധതി മുൻകൂട്ടി ചോദിച്ച് മനസിലാക്കുക.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും കൃത്യമായി പ്ലാൻ ചെയ്യുക.')],
 'പദ്ധതികൾ മുൻകൂട്ടി\nതയ്യാറാക്കുക', topics.CTAS['shoot'][0], theme='new',
 cap_ml='സേവ് ദി ഡേറ്റ് ഷൂട്ട് ചെയ്യുമ്പോൾ റൂട്ട് മാറാൻ സാധ്യതയുണ്ട്. ഓപ്പറേറ്ററോട് കൃത്യമായി ചോദിക്കുക.',
 cap_en='The route might change during a save the date shoot. Always ask the operator clearly.',
 cap_mg='Save the date shoot cheyyumbol route maaraan saadhyathayundu. Operator-odu krithyamaayi chodikkuka.')

duo('shd141', 'prewedding', 'B', 'ferry', 'ഷൂട്ട് ചെയ്യാൻ ബോട്ട് അനുമതി തരുമോ?', [('A', 'wide', 'ടോണീ, ബോട്ടിനുള്ളിൽ ഷൂട്ട് ചെയ്യാൻ അനുമതി ആവശ്യമാണോ?'), ('V', 'V', 'മീരേ, ഓരോ ബോട്ടിന്റെയും നിയമങ്ങൾ വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'തുടക്കത്തിൽ തന്നെ അനുമതി ചോദിച്ചുറപ്പാക്കുക.'), ('V', 'wide', 'എല്ലാം കൃത്യമായി ചോദിച്ചു മനസിലാക്കുക.')],
 'അനുമതി മുൻകൂട്ടി\nചോദിക്കുക', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='ബോട്ടിനുള്ളിൽ ഷൂട്ട് ചെയ്യാൻ അനുമതി വേണം. ഓരോ ബോട്ടിനും നിയമങ്ങൾ മാറും. നിങ്ങൾ ഇതുപോലെയൊന്ന് പ്ലാൻ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Permission is needed to shoot inside the boat. Rules vary by boat. Have you planned something like this?',
 cap_mg='Boat-ullil shoot cheyyaan anumasthi venam. Oru boat-inum niyamangal maarum. Ningal ithupoleyonnu plan cheythittundo?')
