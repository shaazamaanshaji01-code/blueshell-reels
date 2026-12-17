# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd288', 'newly_married', 'A', 'houseboat', 'ഷെയറിങ് ബോട്ടിൽ ഹണിമൂൺ? ഇത് അറിയണം', [('A', 'wide', 'ബൈജൂ, ബോട്ടിൽ മാത്രം ഞങ്ങൾ വേണം. മാറ്റമൊക്കെ എങ്ങനെ അറിയും?'), ('V', 'V', "ലക്ഷ്മീ, വാട്സാപ്പിൽ 'ഏകല' എന്ന് ചോദിക്കൂ. ഉത്തരം എഴുതിക്കോളൂ."), ('A', 'A', 'മറ്റുള്ളവർ വന്നാൽ? അത് നോക്കില്ലേ?'), ('V', 'wide', 'ശരി. അതൊഴിവാക്കാൻ എഴുതിക്കണമല്ലോ. ഇത് ഏറ്റവും വിലപ്പെട്ടത്.'), ('V', 'V', 'ശാന്തത വേണം. ഇത് മറക്കരുത്. റെക്കോർഡ് ഉണ്ടാക്കൂ.'), ('A', 'wide', 'ശരി. ഇന്ന് തന്നെ ബുക്കിംഗിൽ ചോദിക്കാം.')],
 'സ്വകാര്യത മാത്രം വേണം.\nഎഴുതിക്കോളൂ.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ ബോട്ടിൽ സ്വകാര്യത വേണോ? ഷെയറിങ് ഒഴിവാക്കാൻ എഴുതിക്കോളൂ. നിങ്ങളുടെ ബോട്ട് ഏകലാണോ എന്ന് ചോദിക്കൂ?',
 cap_en='Want privacy on your honeymoon boat? Get it in writing to avoid sharing. Ask if it is an exclusive boat.',
 cap_mg='Honeymoon boatil svaakaryaatha venano? Sharing ozivakkunu ezhuthikkoloo. Ningu vechu boat ekalaano ennu chodikka?')

duo('hnd291', 'nri_couple', 'A', 'canal', 'കേക്ക് ആരാണ് കരുതുന്നത്? ഇത് ചോദിക്കണം', [('A', 'wide', 'സുനിലേ, ഹണിമൂൺ കേക്കുണ്ടോ? ആരാണ് എത്തിക്കുന്നത്? എങ്ങനെ?'), ('V', 'V', 'പ്രിയേ, ഓപ്പറേറ്റർ ചോദിക്കൂ. അവർ ചെയ്യുന്നതാണോ? അല്ലെങ്കിൽ നിങ്ങൾ കൊണ്ടുവരേണ്ടതാണോ?'), ('A', 'A', 'ഞങ്ങൾ കൊണ്ടുവരാൻ പറ്റില്ല. അത് അറിയണം.'), ('V', 'wide', 'ശരി. എഴുതിക്കോളൂ. അല്ലെങ്കിൽ നിങ്ങൾ കൊണ്ടുവരണം.'), ('V', 'V', 'കേക്ക് എന്നത് മാത്രം മതി. ആര് ചെയ്യുന്നു എന്ന് ചോദിക്കൂ.'), ('A', 'wide', 'ശരി. ഈ ചോദ്യം ചോദിക്കാം.')],
 'കേക്ക് ആരുടെ ഉത്തരവാദിത്തം?\nഇത് ചോദിക്കൂ.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടിൽ കേക്ക് വേണോ? ആരാണ് കരുതുന്നത് എന്ന് ചോദിക്കൂ. നിങ്ങളുടെ കേക്ക് പ്ലാൻ ചോദിച്ചോ?',
 cap_en='Want a cake on the boat? Ask who is providing it. Do not assume. Did you ask about the cake?',
 cap_mg='Bootil cake venano? Aaroon karuthathu ennu chodikku. Ningu vechu cake plan chodikko?')

duo('hnd292', 'anniversary_couple', 'B', 'veranda', 'കുംബകോം അല്ലെ അലപുഴ? ഇത് അറിയാം', [('A', 'wide', 'ബാലാ, കുമറക്കോം അല്ലെ അലപുഴ? ഹണിമൂണിന് ഏതാണ് നല്ലത്?'), ('V', 'V', 'ശാന്തേ, വ്യത്യസ്തം. ഛേം എല്ലാ കായലുകളും ഒന്നല്ല. സ്ഥലം ഓരോന്നും വ്യത്യസ്തം.'), ('A', 'A', 'ഞങ്ങൾക്ക് സ്വകാര്യത വേണം. അത് ഏത്?'), ('V', 'wide', 'സ്ഥലം ഓരോന്നും ശാന്തത വ്യത്യസ്തം. എഴുതിക്കോളൂ.'), ('V', 'V', 'സ്ഥലം ഓരോന്നും സമയം വ്യത്യസ്തം. ഇത് ചോദിക്കൂ.'), ('A', 'wide', 'ശരി. സ്ഥലം ചോദിക്കാം. എഴുതിക്കോളാം.')],
 'സ്ഥലം ഓരോന്നും വ്യത്യസ്തം.\nഇത് ചോദിക്കൂ.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='കുമറക്കോം അല്ലെ അലപുഴ? സ്ഥലം ഓരോന്നും വ്യത്യസ്തം. നിങ്ങളുടെ സ്ഥലം ചോദിച്ചോ?',
 cap_en='Is Kumarakom the same as Alleppey? Each location has a different vibe. Did you ask about the specific area?',
 cap_mg='Kumarakom alla Alappuzha? Sthalam oronnum vythyastham. Ningu vechu sthalam chodikko?')

duo('hnd295', 'budget_couple', 'B', 'ferry', 'കായൽ വഴി യാത്ര. ഇത് ചോദിക്കണം', [('A', 'wide', 'ടോണീ, കായൽ വഴി യാത്ര. ഇത് ചോദിക്കണം. ഏത് വഴി?'), ('V', 'V', 'മീരേ, റൂട്ട് ചോദിക്കൂ. ദിവസം പ്രതി മാറാം. എഴുതിക്കോളൂ.'), ('A', 'A', 'ഞങ്ങൾക്ക് ശാന്തത വേണം. അത് ഏത് വഴി?'), ('V', 'wide', 'ശാന്തത വേണം. എഴുതിക്കോളൂ. ഇത് പ്രധാനപ്പെട്ടത്.'), ('V', 'V', 'റൂട്ട് ചോദിക്കൂ. അല്ലെങ്കിൽ പിന്നെ തിരിച്ചറിയാൻ പറ്റില്ല.'), ('A', 'wide', 'ശരി. റൂട്ട് ചോദിക്കാം. എഴുതിക്കോളാം.')],
 'റൂട്ട് ചോദിക്കൂ.\nഎഴുതിക്കോളൂ.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='കായൽ വഴി യാത്ര. റൂട്ട് ചോദിക്കൂ. നിങ്ങളുടെ റൂട്ട് ചോദിച്ചോ?',
 cap_en='Canal route trip. Ask for the exact route. Did you ask about your specific route?',
 cap_mg='Kayal vazhi yaatra. Route chodikku. Ningal veru route chodikko?')

