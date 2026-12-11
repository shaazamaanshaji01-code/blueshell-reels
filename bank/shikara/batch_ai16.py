# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd077', 'two_hours_only', 'A', 'canal', 'ഇടവഴികളിലൂടെയുള്ള യാത്ര അറിയാമോ?', [('A', 'wide', 'സുനിലേ, വലിയ ബോട്ടുകൾ എത്താത്ത വഴികളുണ്ട്.'), ('V', 'V', 'പ്രിയേ, അവിടേക്ക് എങ്ങോട്ടാണ് പോകേണ്ടത്?'), ('A', 'A', 'ചെറിയ ബോട്ടുകളിൽ അവിടേക്ക് പോകാം.'), ('V', 'wide', 'ഇടവഴികൾ കാണാൻ ഇത് നല്ലതാണ്.')],
 'ഇടവഴികൾ കാണാം\nസുരക്ഷിതമായി യാത്ര ചെയ്യാം', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='വലിയ ബോട്ടുകൾ പോകാത്ത ചെറിയ തോടുകളിലൂടെ യാത്ര ചെയ്യാൻ ചെറിയ ബോട്ടുകൾ നല്ലതാണ്. ഏതെല്ലാം വഴികളിലൂടെയാണ് പോകുന്നതെന്ന് ചോദിച്ച് മനസ്സിലാക്കുക. ഈ വിവരങ്ങൾ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Small boats are great for exploring narrow canals where big boats cannot go. Ask about the exact routes beforehand. Send this to your friends.',
 cap_mg='Valiya boatukal pokatha cheriya thodukalude yatra cheyyan cheriya boatukal nallathanu. Ethellam vazhikalukandanu pokunnathu enn chodichu manasilakkuka. Itha koottukarkku ayachu kodukku.')

duo('skd079', 'sunset_seeker', 'A', 'sunset', 'സൂര്യാസ്തമയം കാണാൻ എപ്പോൾ ഇറങ്ങണം?', [('A', 'wide', 'ലിജോ, സമയം തെറ്റിയാൽ കാഴ്ച കിട്ടില്ല.'), ('V', 'V', 'രശ്മീ, ഏത് സമയത്താണ് കായലിൽ ഇറങ്ങേണ്ടത്?'), ('A', 'A', 'അതിന് അനുസരിച്ച് സമയം ചോദിക്കുക.'), ('V', 'wide', 'വെളിച്ചം ഉള്ളപ്പോൾ തന്നെ തുടങ്ങുക.')],
 'നല്ല സമയം നോക്കുക\nകാഴ്ചകൾ ആസ്വദിക്കാം', topics.CTAS['shikara'][0], theme='new',
 cap_ml='സൂര്യാസ്തമയം കാണാൻ കായലിൽ ഇറങ്ങേണ്ട കൃത്യമായ സമയം ഓപ്പറേറ്ററോട് ചോദിച്ചു മനസ്സിലാക്കുക. ഇത് മികച്ച അനുഭവത്തിനായി സഹായിക്കും. ഈ വീഡിയോ ആർക്കൊക്കെ അയച്ചു കൊടുക്കും?',
 cap_en='Ask the operator for the best time to head out for sunset views. This helps ensure a great experience. Who will you send this video to?',
 cap_mg='Suryasthmayam kaanan kayalil irangenda krityamaya samayam operatorodu chodichu manasilakkuka. Ith mitcha anubhavathinayi sahayikkum. Ith video aarkkokke ayachu kodukkum?')

duo('skd080', 'elders_short', 'A', 'veranda', 'മുതിർന്നവർ ഒപ്പം ഉണ്ടോ ശ്രദ്ധിക്കുക', [('A', 'wide', 'ബാലാ, കയറാനും ഇറങ്ങാനും ബുദ്ധിമുട്ടാകാം.'), ('V', 'V', 'ശാന്തേ, സുരക്ഷിതമായി എങ്ങനെ കയറണം?'), ('A', 'A', 'ആളുകളുടെ സഹായം തേടാം എപ്പോഴും.'), ('V', 'wide', 'ലൈഫ് ജാക്കറ്റ് എല്ലാവർക്കും ഉറപ്പാക്കൂ.')],
 'സുരക്ഷ പ്രധാനം\nസമാധാനത്തോടെ യാത്ര ചെയ്യാം', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='മുതിർന്നവർ കൂടെയുണ്ടെങ്കിൽ ബോട്ട് യാത്രയിൽ കൂടുതൽ ശ്രദ്ധിക്കണം. കയറാനും ഇറങ്ങാനുമുള്ള സൗകര്യങ്ങൾ മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ വിവരം കുടുംബത്തോടൊപ്പം പങ്കുവെക്കൂ.',
 cap_en='Pay extra attention when elders are on board. Ask about boarding and seating arrangements in advance. Share this information with your family.',
 cap_mg='Muthirnavor koodeyundengil boat yatrayil kooduthal shraddhikanam. Kayaranum iranganumulla soukaryangal munkootti chodichariyuka. Ith vivaram kutumbathodeoppam pankuvekhoo.')

duo('skt081', 'day_trip', 'B', 'jetty', 'ഷിക്കാര യാത്രയ്ക്ക് മുൻപ് ഇത് അയക്കൂ', [('A', 'wide', 'അജ്മലേ, യാത്ര പോകുന്ന കൂട്ടുകാരൻ ഉണ്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, അവന് ഈ കാര്യം അറിയാമോ?'), ('A', 'A', 'എല്ലാം ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'wide', 'ഈ വീഡിയോ അവന് അയച്ചു കൊടുക്കൂ.')],
 'പെട്ടെന്ന് അയക്കൂ\nസഹായമാകട്ടെ', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='അടുത്തതായി യാത്ര പോകാൻ തയ്യാറെടുക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to your friend who is planning a trip soon.',
 cap_mg='Aduthathayi yatra pokan thayyaredunna koottukaranu ith ayachu kodukku.')

