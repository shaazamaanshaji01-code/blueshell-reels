# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skt118', 'sunset_seeker', 'B', 'sunset', '3 കാര്യം: മികച്ച ഷിക്കാര സമയം', [('A', 'wide', 'ലിജോ, മികച്ച സമയം തിരഞ്ഞെടുക്കാൻ 3 കാര്യങ്ങൾ അറിയണം.'), ('V', 'V', 'രശ്മീ, ഏത് സമയമാണ് ബോർഡിങ് പോയിന്റ് എന്ന് ചോദിക്കൂ.'), ('A', 'A', 'ലൈഫ് ജാക്കറ്റുകൾ എല്ലാവർക്കും ഉണ്ടെന്ന് നോക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'കൃത്യമായ സമയം\nതിരഞ്ഞെടുക്കുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='ഷിക്കാര യാത്രയ്ക്ക് പോകുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ ഇതാ. ബോർഡിങ് പോയിന്റും ലൈഫ് ജാക്കറ്റും കൃത്യമായി പരിശോധിക്കുക. ഈ ചെറിയ കാര്യങ്ങൾ യാത്ര സുരക്ഷിതമാക്കും.',
 cap_en='Here are three important things to know before taking a shikara ride. Always check the boarding point and life jackets. These small steps make your trip safe.',
 cap_mg='Shikara yatrakku pokumbol arinjirikkenda moonu karyangal ithanu. Boarding pointum life jacketum sradhikkuka. Ningal ithu sradhikarundo?')

duo('skd120', 'two_hours_only', 'B', 'canal', 'ചെറിയ ബോട്ടിൽ കയറുമ്പോൾ അറിയേണ്ടത്', [('A', 'wide', 'സുനിലേ, ചെറിയ ബോട്ടുകളിൽ കയറുമ്പോൾ എന്താണ് അറിയേണ്ടത്?'), ('V', 'V', 'പ്രിയേ, റൂട്ടുകൾ എല്ലാ ബോട്ടുകൾക്കും ഒരേ പോലെയാണോ?'), ('A', 'A', 'ഓരോ ബോട്ടിനും റൂട്ടുകൾ വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'യാത്രയ്ക്ക് മുൻപ് റൂട്ട് ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'റൂട്ട് വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ചെറിയ ബോട്ടുകളിൽ യാത്ര ചെയ്യുമ്പോൾ റൂട്ടുകൾ ഓരോ ഓപ്പറേറ്റർക്കും വ്യത്യാസപ്പെടാം. അതിനാൽ യാത്രയ്ക്ക് മുൻപ് തന്നെ റൂട്ട് വിവരങ്ങൾ ചോദിച്ചറിയുന്നത് നന്നായിരിക്കും. നിങ്ങൾ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Routes for small boats can vary by operator. It is always better to ask about the route in advance. Do you usually check this before your trip?',
 cap_mg='Cheriya boatil yatra cheyumbol rootukal vyathyasappadam. Athinal yathrakku munpu rootu vivarangal chodichariyunnathu nallathanu. Ningal ithu sradhikarundo?')

duo('skd121', 'day_trip', 'B', 'balcony', 'ഷിക്കാര യാത്രയിൽ എന്ത് ചോദിക്കണം?', [('A', 'wide', 'വിവേക്, യാത്രയ്ക്ക് മുൻപ് എന്തൊക്കെ കാര്യങ്ങൾ ചോദിക്കണം?'), ('V', 'V', 'അമ്മൂ, ഏതൊക്കെ ഏരിയകളിലൂടെയാണ് ബോട്ട് പോകുന്നതെന്ന് നോക്കൂ.'), ('A', 'A', 'സമയം റൂട്ടുകൾ എന്നിവ വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'എഴുതി വാങ്ങി ഉറപ്പുവരുത്തിയ ശേഷം മാത്രം പോവുക.')],
 'എല്ലാം എഴുതി\nവാട്സാപ്പിൽ വാങ്ങുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ഷിക്കാര യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ ചോദിക്കണം എന്ന് അറിയാമോ? റൂട്ടും സമയവും മറ്റു കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക. യാത്ര പോകാൻ ഉദ്ദേശിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know what to ask before planning a shikara trip? Always get the route and timings in writing on WhatsApp. Send this to a friend who is planning a trip.',
 cap_mg='Shikara yatra plan cheyumbol enthellam chodikkanam ennu ariyamo? Rootum samayavum whatsappil ezhuthi vanguka. Yathra pokan udeshikkuna koottukarkku ithu anchu kodukku.')

