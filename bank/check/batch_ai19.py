# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd076', 'burned_before', 'B', 'jetty', 'കഴിഞ്ഞ യാത്രയിൽ വാക്ക് പാലിച്ചില്ലേ?', [('A', 'wide', 'അജ്മലേ, പറഞ്ഞതൊന്നും യാത്രാവേളയിൽ കിട്ടിയില്ല.'), ('V', 'V', 'ഫാത്തിമാ, ഇങ്ങനെ പറ്റിക്കപ്പെടാൻ കാരണമെന്താണ്?'), ('A', 'A', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങിയില്ല.'), ('V', 'wide', 'വാക്കുകൾക്ക് വിലയില്ല, എഴുത്താണ് പ്രധാനം.')],
 'വാക്കുകൾ അല്ല\nഎഴുത്താണ് ഉറപ്പ്.', topics.CTAS['check'][0], theme='new',
 cap_ml='യാത്രയിൽ ലഭിക്കേണ്ട കാര്യങ്ങൾ ഒന്നും വാക്കാൽ പറയരുത്. വാട്സാപ്പിൽ എല്ലാം എഴുതി വാങ്ങി സൂക്ഷിക്കുക. നിങ്ങൾ ഇതുവരെ അങ്ങനെ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Never rely on verbal promises for your trip details. Get everything confirmed in writing on WhatsApp. Have you tried this before?',
 cap_mg='Yathraikku labhikkanada karyangal onnum vaakkal parayaruth. WhatsApp-il ellam ezhuthi vangi sookshikkuka. Ningal ithuvare angane cheythittundo?')

duo('ckd077', 'big_group_booking', 'B', 'ferry', 'കൂട്ടമായി പോകുമ്പോൾ ആളുകൾ കൂടിയാലോ?', [('A', 'wide', 'ടോണീ, കൂടുതൽ ആളുകൾ വരുമ്പോൾ ബോട്ടിൽ പ്രശ്നമാകും.'), ('V', 'V', 'മീരേ, ഇതിനുള്ള പരിഹാരം എന്താണ്?'), ('A', 'A', 'അധിക ആളുകളുടെ നിയമങ്ങൾ മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'പരമാവധി അതിഥികളുടെ എണ്ണം കൃത്യമാക്കുക.')],
 'ആളുകളുടെ എണ്ണം\nമുൻകൂട്ടി പറയുക.', topics.CTAS['check'][0], theme='faq',
 cap_ml='കൂട്ടമായി യാത്ര പോകുമ്പോൾ ആളുകളുടെ എണ്ണവും അതിനുള്ള നിയമങ്ങളും വ്യക്തമായി ചോദിച്ചു മനസ്സിലാക്കുക. കൂട്ടുകാരിൽ ആരെങ്കിലും യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='When travelling in large groups, clear all guest limits and rules in advance. Is anyone you know planning a group trip?',
 cap_mg='Koottamayi yathra pokumbol aalukalude ennavum athinuulla niyamangalum vyakthamayi chodichu manassilakkuka. Koottukaaril arengilum yathra plan cheyyunnundo?')
