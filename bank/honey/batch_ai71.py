# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd339', 'newly_married', 'B', 'homestay', 'ഹണിമൂണിന് ഷെയറിംഗ് ബോട്ട് ഒഴിവാക്കണോ?', [('A', 'wide', 'ജോമോനേ, ഹണിമൂണിന് ഷെയറിംഗ് ബോട്ട് വേണ്ടാ എന്ന് പറയുന്നത് എന്തുകൊണ്ട്?'), ('V', 'V', 'ടീനേ, ഹണിമൂണിന് സ്വകാര്യത വേണം. ഷെയറിംഗ് ബോട്ടിൽ മറ്റുള്ളവരുണ്ടാകാം. അത് അനുകൂലമല്ല.'), ('A', 'A', 'എനിക്ക് സ്വകാര്യ ബോട്ട് വേണം എന്ന് ചോദിച്ചാൽ മതിയോ?'), ('V', 'wide', 'അതേ, രണ്ട് പേർക്ക് മാത്രമുള്ള സ്വകാര്യ ബോട്ട് വേണോ എന്ന് ചോദിക്കണം. ഇത് ലിഖിതമായി വാങ്ങണം.'), ('V', 'V', 'സ്വകാര്യ ബോട്ട് വേണോ എന്ന് വാട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കണം.'), ('A', 'wide', 'ശരി, ഞാൻ ഇപ്പോൾ ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'സ്വകാര്യത വേണോ?\nഇത് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹണിമൂണിന് സ്വകാര്യത വേണം. ഷെയറിംഗ് ബോട്ടിൽ മറ്റുള്ളവരുണ്ടാകാം. രണ്ട് പേർക്ക് മാത്രമുള്ള സ്വകാര്യ ബോട്ട് വേണോ എന്ന് ചോദിക്കൂ.',
 cap_en='Honeymoon requires privacy. Shared boats may have other guests. Ask if you need a private boat for just two people.',
 cap_mg='Honeymoonil privacy venam. Sharing bootil mattullavurunndakam. Randa perku marumulla private boat veno enthu chodikku.')

duo('hnd340', 'budget_couple', 'B', 'kitchen', 'ബോട്ടിൽ കേക്ക് ആർ ഒരുക്കും? ഇത് അറിയണം', [('A', 'wide', 'രാജേഷേ, ഹണിമൂൺ ബോട്ടിൽ കേക്ക് ആർ ഒരുക്കും എന്ന് അറിയേണ്ടേ? ഇത് ചോദിക്കണം?'), ('V', 'V', 'ബിന്ദൂ, അതേ, കേക്ക് ഓപ്പറേറ്റർ നൽകുന്നുണ്ടോ എന്ന് ചോദിക്കുന്നത് അത്യാവശ്യമാണ്.'), ('A', 'A', 'ഞാൻ ചോദിച്ചില്ല. എനിക്ക് കേക്ക് ഉണ്ടാകുമെന്ന് കരുതി.'), ('V', 'wide', 'ബോട്ടിൽ കേക്ക് ഓപ്പറേറ്റർ നൽകില്ല, തന്നെ കൊണ്ടുവരണം എന്ന് ചിലർക്ക് മാത്രം അനുവദിക്കുന്നു. ഇത് മുൻപറിയാം.'), ('V', 'V', 'കേക്ക് ആർ ഒരുക്കും എന്നത് എഴുത്തായി വാട്സ്ആപ്പിൽ ലഭിച്ചു ഉറപ്പിക്കണം.'), ('A', 'wide', 'ശരി, ഞാൻ ഇപ്പോൾ ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'കേക്ക് ആർ?\nഇത് ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഹണിമൂൺ ബോട്ടിൽ കേക്ക് ആർ ഒരുക്കും എന്ന് അറിയേണ്ടത് അത്യാവശ്യമാണ്. ഓപ്പറേറ്റർ നൽകില്ല, തന്നെ കൊണ്ടുവരണം എന്ന് ചിലർക്ക് മാത്രം അനുവദിക്കുന്നു. നിങ്ങളുടെ കേക്ക് ആർ ഒരുക്കും എന്ന് ചോദിച്ചോ.',
 cap_en='It is essential to know who will provide the cake on the honeymoon boat. Some operators do not provide cakes; only guests can bring their own. Have you asked who will provide your cake?',
 cap_mg='Honeymoon bootil cake aar orukku enthu ariyenath athaavashyam. Operator nalukill, thannene konduvanram enthu chilarkum marum anuvadhikkunnu. Ningalude cake aar orukku enthu chodichoo.')

