# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd008', 'kids_food', 'A', 'jetty', 'കുട്ടികൾക്കായി\nപ്രത്യേക ഭക്ഷണം\nബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, ചെറിയ കുട്ടികൾക്ക്\nഎരിവില്ലാത്ത ഭക്ഷണം വേണം.'), ('V', 'V', 'ഫാത്തിമാ, ഇത് എല്ലാ ബോട്ടിലും\nലഭ്യമാണോ?'), ('A', 'A', 'മുൻകൂട്ടി പറഞ്ഞാൽ\nതയ്യാറാക്കി തരും.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വാട്സാപ്പിൽ\nപറഞ്ഞുറപ്പിക്കുക.')],
 'കുട്ടികളുടെ ഭക്ഷണം\nമുൻകൂട്ടി പറയുക', topics.CTAS['food'][0], theme='new',
 cap_ml='ചെറിയ കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ അവർക്ക് കഴിക്കാൻ പാകത്തിലുള്ള ഭക്ഷണം ലഭിക്കുമോ എന്ന് മുൻകൂട്ടി തിരക്കുന്നത് നല്ലതാണ്. ചില ബോട്ടുകളിൽ ഇതിനുള്ള സൗകര്യം ഉണ്ടാകാറുണ്ട്. കുട്ടികൾക്കായി എരിവില്ലാത്ത ഭക്ഷണം എങ്ങനെയാണ് ക്രമീകരിക്കാറുള്ളത്?',
 cap_en='When traveling with small kids, check in advance if child-friendly food without spice can be arranged. Some boats accommodate this request. How do you usually manage food for kids during trips?',
 cap_mg='Cheriya kuttykalumayi yatra cheyyumbol avarukku kazhikkan pakathulla bhakshanam labikkumo ennu munkooti thirakkunnathu nallathanu. Kuttykalkkayi erivillatha bhakshanam enganeyanu kramീകരിക്കാറുള്ളത്?')

duo('fdd009', 'special_diet', 'B', 'balcony', 'അലർജിയുള്ളവർക്ക്\nഭക്ഷണം തയാറാക്കാൻ\nപറ്റുമോ?', [('A', 'wide', 'വിവേക്, ചില ഭക്ഷണങ്ങൾ\nകഴിക്കാൻ പറ്റില്ല.'), ('V', 'V', 'അമ്മൂ, ഈ പ്രശ്നം പലരും\nനേരിടാറുണ്ട്.'), ('A', 'A', 'ആഹാരത്തിലെ ചേരുവകൾ\nമാറ്റാൻ ചോദിക്കാം.'), ('V', 'wide', 'വിവരങ്ങൾ എഴുതി\nവാങ്ങാൻ ശ്രദ്ധിക്കുക.')],
 'ഡയറ്റ് വിവരം\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ചില പ്രത്യേക ആഹാരങ്ങളോട് അലർജിയുള്ളവരോ പ്രത്യേക ഡയറ്റ് പിന്തുടരുന്നവരോ ഉണ്ടെങ്കിൽ അത് യാത്രയ്ക്ക് മുൻപ് ബോട്ട് അധികാരികളെ അറിയിക്കണം. ഭക്ഷണത്തിൽ വരുത്തേണ്ട മാറ്റങ്ങൾ കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ആരോഗ്യപരമായ കാരണങ്ങളാൽ നിങ്ങൾ ഭക്ഷണത്തിൽ എന്തെങ്കിലും നിയന്ത്രണങ്ങൾ പാലിക്കാറുണ്ടോ?',
 cap_en='If anyone has food allergies or follows a special diet, inform the operator before the trip. Clearly ask about modifying the dishes. Do you follow any specific dietary restrictions during travels?',
 cap_mg='Chelu prathyeka aharangalodu allergy ullavaro special diet pinthudarunnavaro undengil athu yatrakku munpu boat adhikarikale ariyikkanam. Bhakshanathil varuthenda mattangal chodhichu manasasilakkuka. Ningal diet nokkarundoo?')

duo('fdd012', 'seafood_lover', 'B', 'hotellobby', 'എല്ലാ ബോട്ടിലും\nഒരേ പോലെയാണോ\nഭക്ഷണം ലഭിക്കുന്നത്?', [('A', 'wide', 'ജെയ്സൺ, ഭക്ഷണക്രമം എല്ലായിടത്തും\nഒരുപോലെയാകില്ല.'), ('V', 'V', 'നീതൂ, ഇത് വലിയൊരു\nസംശയമാണ്.'), ('A', 'A', 'ഓരോ ബോട്ടിലും മെനു\nവ്യത്യസ്തമായിരിക്കും.'), ('V', 'wide', 'വിശദാംശങ്ങൾ കൃത്യമായി\nചോദിക്കുക.')],
 'കൃത്യമായ വിവരം\nവാട്സാപ്പിൽ വാങ്ങുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടിലെ ഭക്ഷണം എല്ലാ സ്ഥലങ്ങളിലും ഒരേപോലെയാണെന്ന് കരുതരുത്. ബോട്ടുകൾ മാറുന്നതനുസരിച്ച് ഭക്ഷണക്രമത്തിലും മാറ്റം വരാം. ഈ കൂട്ടുകാരനാണ് ഇത്തരം കാര്യങ്ങൾ ശ്രദ്ധിക്കാതെ പെട്ടുപോകുന്നത്, ഈ റീൽ അവന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Don't assume that houseboat food is identical everywhere. Menus change based on the boat and operator. Send this reel to your friend who always forgets to check these travel details.",
 cap_mg='Houseboatile bhakshanam ella sthalangalilum ore poleyannennu karutharuthu. Bootukal marunnathanusarichu bhakshanakramathilum mattam varam. Indhu friendine send cheyyu send_to_friend')

