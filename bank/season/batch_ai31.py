# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd146', 'festival_seeker', 'B', 'canal', 'ഓണം സമയത്തു ഹൗസ്ബോട്ട് അറിയേണ്ടതുണ്ട്', [('A', 'wide', 'സുനിലേ, ഓണം അവധിക്ക് യാത്ര പോകുമ്പോൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'പ്രിയേ, എന്തൊക്കെ കാര്യങ്ങൾ നമ്മൾ ചോദിക്കണം?'), ('A', 'A', 'റൂട്ടും സമയവും അന്നേ ദിവസം വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക.')],
 'ഓണം യാത്ര\nശ്രദ്ധയോടെ പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം അവധി ദിവസങ്ങളിൽ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ. റൂട്ടും സമയവും മാറാൻ സാധ്യതയുണ്ട്. വിവരങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.',
 cap_en='Planning a houseboat trip during Onam holidays? Routes and timings can change. Always get the details in writing.',
 cap_mg='Onam avadhi divasangalil houseboat yatra cheyumbol. Route-um samayavum maram. Vivarangal munkootty chodichu manasilakkuka.')

duo('snt148', 'long_weekend', 'B', 'ferry', '3 കാര്യം: ഗൾഫ് സ്കൂൾ അവധിയിൽ വരുമ്പോൾ', [('A', 'wide', 'ടോണീ, നാട്ടിൽ വരുമ്പോൾ എല്ലാവരും ഒത്തുചേരുന്ന സമയമാണിത്.'), ('V', 'V', 'മീരേ, ഈ ദിവസങ്ങളിൽ വലിയ തിരക്ക് അനുഭവപ്പെടാറുണ്ട്.'), ('A', 'A', 'റൂം ബുക്ക് ചെയ്യുമ്പോൾ വിവരങ്ങൾ ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'അവധി യാത്ര\nമുൻകൂട്ടി പ്ലാൻ ചെയ്യൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='ഗൾഫ് സ്കൂൾ അവധി സമയത്ത് നാട്ടിൽ വരുമ്പോൾ. ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഇത്തരം യാത്രകൾ എങ്ങനെ ആസൂത്രണം ചെയ്യാം?',
 cap_en='Coming home during Gulf school holidays? Keep these tips in mind while planning a houseboat trip. How do you plan your family trips?',
 cap_mg='Gulf school avadhi samayathu nattil varumbol. Houseboat yatra plan cheyyunna var ee karyangal shradhikkuka. Intharam yatrakal engane aasoothranam cheyyam?')

duo('snt150', 'monsoon_lover', 'B', 'canal', '3 കാര്യം: സീസൺ യാത്രയിൽ ചോദിക്കേണ്ടത്', [('A', 'wide', 'സുനിലേ, യാത്ര പോകും മുൻപ് ബോട്ടിലെ കാര്യങ്ങൾ അറിയണം.'), ('V', 'V', 'പ്രിയേ, എസി പ്രവർത്തിക്കുന്ന സമയം വ്യക്തമായി ചോദിക്കൂ.'), ('A', 'A', 'റൂട്ടും ബോട്ട് യാത്രയുടെ സമയവും ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'സീസൺ യാത്ര\nവിവരങ്ങൾ ചോദിച്ചറിയൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='സീസൺ സമയത്ത് ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ. ബോട്ട് ഉടമയോട് ചോദിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഇത്തരം യാത്രകളിൽ നിങ്ങൾ എന്തൊക്കെ ശ്രദ്ധിക്കാറുണ്ട്?',
 cap_en='Traveling in a houseboat during the season? Important things to ask the operator before confirming. What do you usually check?',
 cap_mg='Season samayathu houseboat yatra cheyumbol. Boat utmayodu chodikkenda pradhana karyangal endokkeyanu? Intharam yatrakalil ningal endokke shradhikkarundu?')

