# group: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd026', 'college_friends', 'B', 'jetty', '5 പേർ കൂട്ടം, ഒരു ബോട്ട് മതിയോ?', [('A', 'wide', 'അജ്മലേ, ഞങ്ങൾ അഞ്ച് പേരാണ്, ഒരു ഹൗസ്\u200cബോട്ട് മതി എന്ന് ഉറപ്പില്ല.'), ('V', 'V', 'ഫാത്തിമാ, അങ്ങനെ ആണെങ്കിൽ, എന്ത് ചോദിക്കണം?'), ('A', 'A', 'ബോട്ട് ശേഷി, ആവശ്യമെങ്കിൽ രണ്ടാമത്തെ ബോട്ട്, എഴുത്തിൽ ഉറപ്പാക്കുക.'), ('V', 'wide', 'എല്ലാം വാട്ട്സ്ആപ്പ്‑ൽ സ്ഥിരീകരിച്ച്, ആശങ്കകൾ ഒഴിവാക്കാം.')],
 'എല്ലാം എഴുതിത്തീർക്കൂ\nആശങ്കകളില്ലാതെ സഞ്ചരിക്കുക', topics.CTAS['group'][0], theme='faq',
 cap_ml='ഹൗസ്\u200cബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ശേഷി ഉറപ്പാക്കുക. മാറ്റം വന്നാൽ വാട്ട്സ്ആപ്പ്‑ൽ എഴുതിത്തീർക്കുക. നിങ്ങൾക്ക് ഏത് വിവരങ്ങൾ ചോദിക്കണം?',
 cap_en='Confirm boat capacity before booking. Get any changes in writing via WhatsApp. What do you ask?',
 cap_mg='Houseboat book cheyyumbo capacity confirm cheyyuka. Change varumbol WhatsApp il confirm cheyyuka. Ningal evide ask cheyyunnu?')

duo('grd027', 'office_friends', 'B', 'houseboat', 'ഗ്രൂപ്പിൽ സംഗീതം, നിയമം എന്ത്?', [('A', 'wide', 'ബൈജൂ, എന്റെ ഓഫീസ് ടീം 8 പേർ, സംഗീതം ഇടാൻ ആലോചിക്കുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ബോട്ടിൽ പാട്ട് വെക്കാൻ നിയന്ത്രണമുണ്ടോ?'), ('A', 'A', 'മ്യൂസിക് സമയം, വോള്യം ചോദിച്ച്, എഴുത്തിൽ ഉറപ്പാക്കുക.'), ('V', 'wide', 'അവസാനം, എല്ലാ അംഗങ്ങളും സന്തോഷത്തോടെ.')],
 'മ്യൂസിക് നിയമം ചോദിക്കൂ\nസന്തോഷം ഉറപ്പാക്കൂ', topics.CTAS['group'][0], theme='crm',
 cap_ml='മ്യൂസിക് സമയം, വോള്യം ഓപ്പറേറ്ററോട് ചോദിക്കുക. എഴുത്തിൽ ഉറപ്പാക്കുക. നിങ്ങളുടെ ഗ്രൂപ്പിന് ഏത് പ്ലേലിസ്റ്റ് വേണം?',
 cap_en='Ask about music timing and volume with the operator. Get it in writing. What playlist does your group want?',
 cap_mg='Music timing, volume operator ne chodhikkuka. WhatsApp il confirm cheyyuka. Ningalude group ku evide playlist venam?')

