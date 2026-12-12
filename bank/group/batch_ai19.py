# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd092', 'college_friends', 'B', 'canal', 'യാത്രയ്ക്കിടയിൽ കൂട്ടുകാർ കൂടിയാലോ?', [('A', 'wide', 'സുനിലേ, അവസാന നിമിഷം ആളെണ്ണം കൂടിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'പ്രിയേ, ഇത് പലർക്കും വരുന്ന പ്രധാന പ്രശ്നമാണ്.'), ('A', 'A', 'ബോട്ടിന്റെ ശേഷി അനുസരിച്ച് നിയമങ്ങൾ മാറിയേക്കാം.'), ('V', 'wide', 'ആളെണ്ണം മാറ്റങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'മാറ്റങ്ങൾ വരുമ്പോൾ\nനേരത്തെ സംസാരിക്കുക', topics.CTAS['group'][0], theme='crm',
 cap_ml='കോളജ് കൂട്ടുകാർ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ പെട്ടെന്ന് ആളെണ്ണം കൂടിയാൽ ഉണ്ടാകുന്ന പ്രയാസങ്ങൾ ഒഴിവാക്കാൻ മുൻകൂട്ടി ചോദിക്കുക. ഇത് നിങ്ങളുടെ യാത്ര കൂടുതൽ സുഗമമാക്കും.',
 cap_en='Changes in group size at the last minute can happen. Always ask the operator in advance about how they handle extra guests.',
 cap_mg='College kootukar yathra plan cheyyumbol pettannu aal ennam koodiyal undakunna prayasangal ozhivakkan munkooti chodikkuka. Ithil enthellam shradhikkanam?')

duo('grd096', 'big_gang', 'A', 'ferry', 'രണ്ട് ബോട്ട് വേണ്ടിയാൽ എങ്ങനെ?', [('A', 'wide', 'ടോണീ, വലിയ സംഘമാണെങ്കിൽ ഒരു ബോട്ട് പോരാതെ വരാം.'), ('V', 'V', 'മീരേ, രണ്ട് ബോട്ടുകൾ ഒരേസമയം ഏകോപിപ്പിക്കുന്നത് എങ്ങനെ?'), ('A', 'A', 'യാത്രയിൽ ഒപ്പം സഞ്ചരിക്കാൻ ചില കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'wide', 'ഇക്കാര്യങ്ങൾ ഓപ്പറേറ്ററോട് ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'രണ്ട് ബോട്ട് വേണ്ടിവന്നാൽ\nമുൻകൂട്ടി ആലോചിക്കുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='വലിയ ഗ്രൂപ്പുകൾക്ക് യാത്ര ചെയ്യാൻ രണ്ട് ബോട്ടുകൾ ആവശ്യമായി വന്നേക്കാം. ഇവ തമ്മിലുള്ള ക്രമീകരണങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കുന്നത് യാത്ര എളുപ്പമാക്കും.',
 cap_en='Large groups might need two boats for their trip. Coordinating them properly requires asking the right questions in advance.',
 cap_mg='Valiya grouppukalkku yathra cheyyan randu bottukal avashyamayi vannekam. Iva thammilulla kramakaranangalepparri munkooti chodikkuka.')
