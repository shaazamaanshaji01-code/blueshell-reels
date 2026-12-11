# season: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snd032', 'festival_seeker', 'A', 'homestay', 'ഓണം ദിവസങ്ങളിൽ യാത്രാ റൂട്ട് മാറുമോ?', [('A', 'wide', 'ജോമോനേ, ഓണം പോലുള്ള വിശേഷ ദിവസങ്ങളിൽ തിരക്ക് കൂടും.'), ('V', 'V', 'ടീനേ, ഈ ദിവസങ്ങളിൽ റൂട്ടുകളിൽ മാറ്റം വരാറുണ്ടോ?'), ('A', 'A', 'അന്നത്തെ ദിവസത്തെ റൂട്ട് വിവരങ്ങൾ ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ കൃത്യമായ വിവരം എഴുതി വാങ്ങുക.')],
 'വിശേഷ ദിവസങ്ങളിൽ\nറൂട്ടുകൾ ചോദിക്കുക', topics.CTAS['season'][0], theme='new',
 cap_ml='ഓണം പോലെയുള്ള ആഘോഷ ദിവസങ്ങളിൽ യാത്രാ റൂട്ടുകളിൽ മാറ്റങ്ങൾ വരാം. ഇത് മുൻകൂട്ടി ചോദിച്ച് മനസ്സിലാക്കുക. ഈ റീൽ ആർക്കാണ് അയക്കേണ്ടത്?',
 cap_en='Festival days and holidays can bring changes to regular routes. Always check these details beforehand. Who needs to see this?',
 cap_mg='ഓണം പോലുള്ള വിശേഷ ദിവസങ്ങളിൽ റൂട്ടുകൾ മാറാൻ സാധ്യതയുണ്ട്. വാട്സാപ്പിൽ വിവരങ്ങൾ ചോദിച്ചു വാങ്ങുക. ഇത് ആർക്കാണ് അയച്ചു കൊടുക്കേണ്ടത്?')

duo('snt033', 'monsoon_lover', 'B', 'houseboat', '3 കാര്യം: ഫെസ്റ്റിവൽ സീസൺ യാത്ര', [('A', 'wide', 'ബൈജൂ, ഫെസ്റ്റിവൽ സീസണിൽ യാത്ര ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കാൻ.'), ('V', 'V', 'ലക്ഷ്മീ, ആദ്യമായി തീയതികളും സമയവും കൃത്യമായി നോക്കുക.'), ('A', 'A', 'രണ്ടാമതായി റൂട്ടുകളിൽ മാറ്റമുണ്ടോ എന്ന് ചോദിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'ഫെസ്റ്റിവൽ സീസൺ\nയാത്രയ്ക്കുള്ള ടിപ്സ്', topics.CTAS['season'][1], theme='tip',
 cap_ml='ഈ മൂന്ന് കാര്യങ്ങൾ ഫെസ്റ്റിവൽ സീസൺ യാത്രകളിൽ ശ്രദ്ധിക്കുക. തീയതിയും റൂട്ടും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Keep these three points in mind for festival season travel. Always get route details in writing. Share this tip with your friends.',
 cap_mg='ഫെസ്റ്റിവൽ സീസൺ യാത്രകളിൽ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. റൂട്ടും സമയവും വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങുക. ഇത് ആർക്കാണ് അയച്ചു കൊടുക്കേണ്ടത്?')

