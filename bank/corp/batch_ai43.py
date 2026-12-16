# corp: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd182', 'client_hosting', 'B', 'canal', 'ക്ലയന്റ് യാത്രയിൽ ഏത് ബോട്ടാണ് നല്ലത്?', [('A', 'wide', 'സുനിലേ, ക്ലയന്റിനൊപ്പം യാത്ര ചെയ്യുമ്പോൾ ഏത് ബോട്ട് തിരഞ്ഞെടുക്കാൻ?'), ('V', 'V', 'പ്രിയേ, ആളുകളുടെ എണ്ണവും ആഹാര ആവശ്യങ്ങളും നോക്കി ചോദിക്കൂ.'), ('A', 'A', 'ക്ലയന്റിന് പ്രത്യേക ആവശ്യങ്ങൾ ഉണ്ടാകും.'), ('V', 'wide', 'അതെ, അത് ബോട്ട് ഓപ്പറേറ്റർക്ക് അറിയിക്കൂ. മെനു മാറ്റം ചോദിക്കൂ.'), ('V', 'V', 'വാട്സാപ്പിൽ എഴുത്ത് ഉറപ്പാക്കിയാൽ സുരക്ഷിതമാണ്.'), ('A', 'wide', 'അതെ, ക്ലയന്റിനെ സന്തോഷിപ്പിക്കാൻ ഇത് വേണം.')],
 'എഴുതി ഉറപ്പാക്കിയാൽ\nക്ലയന്റ് സന്തോഷിക്കും', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റുമൊപ്പം ആലപ്പുഴ ഹൗസ്ബോട്ട് ടൂർ. ആഹാരം, സമയം എന്നിവ ചോദിക്കൂ. നിങ്ങളുടെ ക്ലയന്റ് യാത്രകളും ഇങ്ങനെയാണോ?',
 cap_en='Alappuzha houseboat trip with clients. Ask about food and timing. Is your client trip planned this way?',
 cap_mg='Client-oppum Alappuzha houseboat tour. Aaharam, time chodikkoo. Nee client trip ingnaaynaano?')
