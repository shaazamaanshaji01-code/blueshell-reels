# honey: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd114', 'newly_married', 'B', 'houseboat', 'ഹണിമൂൺ യാത്രയ്ക്ക്\nതനിച്ചൊരു ബോട്ട്\nകിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, രണ്ട് പേർക്ക് മാത്രമായി ബോട്ട് കിട്ടുമോ എന്ന് സംശയമാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ഹൗസ്ബോട്ടിൽ സ്വകാര്യത കിട്ടാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'സ്വന്തമായി ബോട്ട് വേണമെങ്കിൽ ബുക്കിങ്ങിന് മുൻപ് ചോദിക്കണം.'), ('V', 'wide', 'സംശയങ്ങൾ വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നത് നല്ലതാണ്.')],
 'കാര്യങ്ങൾ ചോദിച്ച്\nവാട്സാപ്പിൽ വാങ്ങൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ സ്വകാര്യത ആഗ്രഹിക്കുന്നവർ മുൻകൂട്ടി വിവരങ്ങൾ ചോദിക്കണം. ഓരോ ബോട്ടിലെയും സൗകര്യങ്ങൾ വ്യത്യസ്തമാണ്. കൂടുതൽ അറിയാൻ എന്താണ് ചെയ്യേണ്ടത്?',
 cap_en='Couples planning an Alleppey houseboat trip should ask about privacy details in advance. Facilities vary by boat. What would you like to know?',
 cap_mg='Alappuzha houseboat yathrayil privacy aagrahikkunnavar munkootti vivarangal chodikkanam. Orodha boatilum soukaryangal vyathyastham aanu. Kooduthal ariyaan enthaanu cheyyendath?')

duo('hnd115', 'surprise_planner', 'A', 'veranda', 'കേക്ക് സർപ്രൈസ്\nനൽകാൻ പ്ലാൻ\nഉണ്ടോ?', [('A', 'wide', 'ബാലാ, ഹണിമൂൺ യാത്രയിൽ കേക്ക് സർപ്രൈസ് നൽകാൻ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'ശാന്തേ, അലങ്കാരങ്ങളും കേക്കും ബോട്ട് ഉടമകൾ തരുമോ?'), ('A', 'A', 'ഓരോ ബോട്ടിലും സേവനങ്ങൾ വ്യത്യസ്തമാണ്, മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'സർപ്രൈസ് വിവരങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് വ്യക്തമാക്കൂ.')],
 'സർപ്രൈസ് കാര്യങ്ങൾ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ പ്രത്യേക അലങ്കാരങ്ങളോ കേക്കോ വേണമെങ്കിൽ നേരത്തെ ചോദിക്കണം. എല്ലാ ബോട്ടുകളിലും ഇത് ലഭ്യമാകണം എന്നില്ല. നിങ്ങൾക്ക് എന്താണ് ചോദിച്ചറിയേണ്ടത്?',
 cap_en='If you want special decorations or cake on a houseboat, ask in advance. Extras vary by operator. What details do you need?',
 cap_mg='Houseboatil special decorations aano cake aano venamengil neerathe chodikkanam. Ellam boatilum ithu labhyamaakananam ennilla. Njangalodu enthaanu chodikkendath?')

duo('hnd116', 'budget_couple', 'B', 'sunset', 'ഹണിമൂൺ യാത്രയ്ക്ക്\nപോകുന്നവർ ഇത്\nകാണൂ', [('A', 'wide', 'ലിജോ, മുറിയിലെ എസി സമയവും റൂട്ടും എങ്ങനെ അറിയും?'), ('V', 'V', 'രശ്മീ, ഓരോ ബോട്ടിലും സമയക്രമം ഒന്നുപോലെയാണോ?'), ('A', 'A', 'എസി സമയവും റൂട്ടും ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടും.'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് സുരക്ഷിതമാണ്.')],
 'ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിലെ എസി സമയവും റൂട്ടും ഓരോ ബോട്ടിലും വ്യത്യാസപ്പെടും. യാത്രയ്ക്ക് മുൻപ് വാട്സാപ്പിൽ വിവരങ്ങൾ വ്യക്തമാക്കുക. ഹണിമൂൺ പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='AC hours and cruise routes vary for each houseboat. Get details confirmed on WhatsApp before booking. Share this with a friend planning a honeymoon trip.',
 cap_mg='Houseboatile AC samayavum routum orro boatilum vyathyastham aanu. Yathraykku munpu WhatsAppil vivarangal chodikkya. Honeymoon plan cheyyunna koottukaaranu ithu ayachukodukkoo.')

duo('hnd117', 'nri_couple', 'A', 'canal', 'കായലിലെ ശാന്തമായ\nവഴികൾ എങ്ങനെ\nകാണാം?', [('A', 'wide', 'സുനിലേ, ബോട്ടിൽ ശാന്തമായ വഴികളിലൂടെ പോകാൻ സാധിക്കുമോ?'), ('V', 'V', 'പ്രിയേ, വൈകുന്നേരത്തെ കാഴ്ചകൾ കാണുന്ന സമയം എല്ലാവർക്കും ഒരുപോലെയാണോ?'), ('A', 'A', 'സഞ്ചരിക്കുന്ന വഴിയും കാഴ്ച കാണുന്ന സമയവും ബോട്ടുകൾക്ക് അനുസരിച്ച് മാറും.'), ('V', 'wide', 'റൂട്ടും സമയവും മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കൂ.')],
 'റൂട്ടും സമയവും\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='കായൽ യാത്രയിലെ റൂട്ടുകളും സൂര്യാസ്തമയ സമയവും ബോട്ടുകൾക്ക് അനുസരിച്ച് മാറാം. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ചോദിച്ചറിയുക. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Cruising routes and sunset views depend on the boat and day. Always ask details beforehand. Do you have any questions?',
 cap_mg='Kaayal yathrayile routukalum sunset samayavum boatukalkku anusarichu maaram. Book cheyyunnathinu munpu chodichariya. Ningalude samshayangal enthokkeyaanu?')

duo('hnd118', 'anniversary_couple', 'A', 'homestay', 'ബോട്ടിലെ കിടപ്പുമുറികൾ\nഎല്ലാം ഒരുപോലെയാണോ?', [('A', 'wide', 'ജോമോനേ, ഹൗസ്ബോട്ടിലെ മുറികളുടെ വിവരങ്ങൾ എങ്ങനെ കൃത്യമായി അറിയാം?'), ('V', 'V', 'ടീനേ, കിടപ്പുമുറിയുടെ എണ്ണവും സൗകര്യവും മുൻകൂട്ടി ചോദിക്കണോ?'), ('A', 'A', 'ബോട്ടിന്റെ തരം അനുസരിച്ച് മുറികളുടെ എണ്ണം മാറും.'), ('V', 'wide', 'റൂം സൗകര്യങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് വ്യക്തമാക്കൂ.')],
 'മുറിയുടെ വിവരങ്ങൾ\nമുൻകൂട്ടി അറിയൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ടുകളിലെ മുറികളുടെ എണ്ണവും സൗകര്യങ്ങളും വ്യത്യസ്തമാണ്. സംശയങ്ങൾ വാട്സാപ്പിൽ ചോദിച്ച് വ്യക്തമാക്കുന്നത് നല്ലതാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Number of bedrooms and amenities vary by boat. It is best to ask and confirm via WhatsApp. What would you like to ask us?',
 cap_mg='Houseboatukalile roomukalude ennavum soukaryangalum vyathyastham aanu. Samshayangal WhatsAppil chodichu vyakthamakkukayaaanu nallathu. Kooduthal vivarangalkku chodhyangal comment cheyyoo.')

duo('hnd119', 'newly_married', 'B', 'jetty', 'ഭക്ഷണവും സമയവും\nനേരത്തെ അറിയാൻ\nഎന്തു ചെയ്യണം?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിലെ ഭക്ഷണക്രമവും സമയവും എങ്ങനെയാണ്?'), ('V', 'V', 'ഫാത്തിമാ, സമയവും ഭക്ഷണവും എല്ലാ ദിവസവും ഒരുപോലെയാണോ?'), ('A', 'A', 'ചെക്ക് ഇൻ സമയവും ഭക്ഷണവും ബോട്ടുകൾ അനുസരിച്ച് വ്യത്യാസപ്പെടും.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ വാട്സാപ്പ് വഴി ചോദിച്ച് അറിയൂ.')],
 'വിവരങ്ങൾ എല്ലാം\nവാട്സാപ്പിൽ എഴുതി വാങ്ങൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ചെക്ക് ഇൻ സമയവും ഭക്ഷണക്രമവും ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും. ബുക്കിങ്ങിന് മുൻപ് സന്ദേശത്തിലൂടെ ചോദിക്കൂ. നിങ്ങൾക്ക് എന്താണ് അറിയേണ്ടത്?',
 cap_en='Check-in timings and menus vary across houseboats. Always clarify details via WhatsApp message. What do you wish to know?',
 cap_mg='Check-in samayavum bhakshanavum orro boatilum vyathyastham ayirikkum. Bookinginu munpu message vazhi chodikkaya. Ningalkku enthaanu ariyeendath?')

duo('hnt120', 'surprise_planner', 'B', 'balcony', '3 കാര്യങ്ങൾ:\nയാത്രയ്ക്ക് മുൻപ്\nവാട്സാപ്പിൽ ചോദിക്കൂ', [('A', 'wide', 'വിവേക്, ഹണിമൂൺ യാത്രയിൽ പ്രധാനമായും എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'അമ്മൂ, എസി സമയവും സ്വകാര്യതയും എങ്ങനെ അറിയും?'), ('A', 'A', 'സ്വകാര്യത, എസി സമയം, റൂം വിവരങ്ങൾ എന്നിവ വാട്സാപ്പിൽ ചോദിക്കണം.'), ('V', 'wide', 'കാര്യങ്ങൾ എഴുതി വാങ്ങുന്നത് അബദ്ധങ്ങൾ ഒഴിവാക്കും.')],
 'മൂന്ന് കാര്യങ്ങൾ\nചോദിച്ച് മനസ്സിലാക്കൂ', topics.CTAS['honey'][0], theme='tip',
 cap_ml='ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ സ്വകാര്യത, എസി സമയം, റൂം എന്നിവയെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കണം. വിവരങ്ങൾ സന്ദേശമായി സൂക്ഷിക്കുക. കൂടുതൽ വഴികാട്ടലുകൾ വേണമെന്നുണ്ടോ?',
 cap_en='When planning a trip, ask about privacy, AC hours, and rooms in advance. Get all details written down. Need more guidance?',
 cap_mg='Honeymoon yathra plan cheyyumpol privacy, AC samayam, room ennivaye kurichu munkootti chodikkanam. Vivarangal message aayi sookshikkuka. Kooduthal vazhikaattalukal venamennundo?')

