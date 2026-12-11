# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd022', 'surprise_planner', 'A', 'jetty', 'സർപ്രൈസ് കേക്ക് വേണം.\nആരാണ് കരുതുന്നത്?\nഇത് ശ്രദ്ധിക്കൂ.', [('A', 'wide', 'അജ്മലേ, എനിക്ക് ഭാര്യയ്ക്ക് സർപ്രൈസ് കേക്ക് വേണം. ബോട്ടിൽ കിട്ടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, എല്ലാവരും അത് കരുതിയിരിക്കും. പക്ഷേ അത് ഉറപ്പല്ല.'), ('A', 'A', 'ഓപ്പറേറ്റർ ചോദിച്ച്, കേക്ക് ഉണ്ടോ എന്ന് വാട്ട്സാപ്പിൽ ഉറപ്പുവരുത്തണം.'), ('V', 'wide', 'ലിഖിതം കിട്ടിയില്ലെങ്കിൽ സർപ്രൈസ് പ്ലാൻ മാറ്റി വെയ്ക്കൂ.')],
 'വാഗ്ദാനം കേൾക്കരുത്.\nലിഖിതം ചോദിക്കൂ.', topics.CTAS['honey'][0], theme='crm',
 cap_ml='സർപ്രൈസ് കേക്ക് വേണമെങ്കിൽ, അത് ബോട്ടിൽ ഉണ്ടോ എന്ന് ഓപ്പറേറ്റർ ചോദിക്കണം. എല്ലാ ബോട്ടുകളിലും കേക്ക് ഉണ്ടാകണമെന്നില്ല. വാട്ട്സാപ്പിൽ ചോദിച്ച് ഉത്തരം ലിഖിതമായി വാങ്ങുക. നിങ്ങളുടെ ബോട്ടിൽ കേക്ക് ഉണ്ടോ?',
 cap_en='If you want a surprise cake, ask the operator if it is available. Not all boats have cakes. Ask on WhatsApp and get the answer in writing. Does your boat have a cake?',
 cap_mg='Surprise cake venumenkil, ath boat-il undo ennodu operator chodikkanam. Ellaa boatukalum cake undaakanna mella. WhatsApp-il chodikku answer likhithamaayi vaangu. Ninge boat-il cake undo?')

duo('hnd023', 'budget_couple', 'A', 'canal', 'സൂര്യൻ മറയുന്ന കാഴ്ച.\nആരാണ് തോൽക്കുന്നത്?\nഇത് ശ്രദ്ധിക്കൂ.', [('A', 'wide', 'സുനിലേ, സൂര്യൻ മറയുന്ന കാഴ്ച കാണാൻ ബോട്ട് വേണം. എപ്പോൾ?'), ('V', 'V', 'പ്രിയേ, അത് ദിവസം തോറും മാറും. ഒരു നിശ്ചിത സമയമില്ല.'), ('A', 'A', 'ഓപ്പറേറ്റർ ചോദിച്ച്, ആ ദിവസത്തെ സമയം വാട്ട്സാപ്പിൽ ഉറപ്പുവരുത്തണം.'), ('V', 'wide', 'സമയം അറിയില്ലെങ്കിൽ കാഴ്ച കിട്ടില്ല.')],
 'സമയം ചോദിക്കൂ.\nകാഴ്ച കിട്ടും.', topics.CTAS['honey'][0], theme='new',
 cap_ml='സൂര്യൻ മറയുന്ന കാഴ്ച കാണാൻ, ആ ദിവസത്തെ സമയം ഓപ്പറേറ്റർ ചോദിക്കണം. അത് ദിവസം തോറും മാറും. വാട്ട്സാപ്പിൽ ചോദിച്ച് ഉത്തരം ലിഖിതമായി വാങ്ങുക. നിങ്ങളുടെ ദിവസത്തെ സമയം എന്താണ്?',
 cap_en='To see the sunset, ask the operator for the time on that day. It changes daily. Ask on WhatsApp and get the answer in writing. What is the time on your day?',
 cap_mg='Sunset kazhcha kaanan, aa divasathe samayam operator chodikkanam. Ath divasam thorum marum. WhatsApp-il chodikku answer likhithamaayi vaangu. Ninge divasathe samayam enthan?')
