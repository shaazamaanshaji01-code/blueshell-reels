# shoot: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('shd005', 'content_creator', 'B', 'canal', 'ഡ്രോൺ ഉപയോഗിക്കാൻ അനുമതി എങ്ങനെ നേടാം?', [('A', 'wide', 'സുനിലേ, ക്യാനലിൽ ഡ്രോൺ ഉപയോഗിക്കാൻ ആശങ്കയുണ്ട്?'), ('V', 'V', 'പ്രിയേ, ഇത് നിയമപരമായി സുരക്ഷിതമോ?'), ('A', 'A', 'ഇന്ത്യയുടെ ഡ്രോൺ നിയമം അനുസരിച്ച്, മുൻകൂട്ടി അനുമതി തേടണം; ഓപ്പറേറ്ററോട് ചോദിക്കുക.'), ('V', 'wide', 'അനുമതി ഇല്ലാതെ പറക്കുന്നത് ഒഴിവാക്കൂ.')],
 'അനുമതി ഉറപ്പാക്കുക\nപ്ലാനിംഗ് പ്രധാനമാണ്', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='ക്യാനലിൽ ഡ്രോൺ ഉപയോഗിക്കാൻ മുൻകൂട്ടി അനുമതി ആവശ്യമാണ്. ഓപ്പറേറ്ററോട് അതു പരിശോധിക്കാൻ പറയൂ. ഇതു നിങ്ങള്\u200dക്ക് ഉപകരിക്കുമോ?',
 cap_en='A prior permission is required to fly a drone over a canal. Ask the operator to verify it. Does this help you?',
 cap_mg='Canal drone permission vendi. Operator ninn confirm cheyyuka. Ith useful ano?')

duo('shd007', 'brand_shoot', 'A', 'jetty', 'ബിസിനസ് ഷൂട്ട്, ലൈറ്റിംഗ് എവിടെ?', [('A', 'wide', 'അജ്മലേ, ബ്രാൻഡ് ഷൂട്ട് ഹൗസ്\u200cബോട്ടിൽ ലൈറ്റിംഗ് ഉറപ്പാക്കാൻ ബുദ്ധിമുട്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, ഏത് സമയം മികച്ചത്?'), ('A', 'A', 'ഗോൾഡൻ ഓവർ രാവിലെ, സന്ധ്യക്ക് മുൻപേ, ഓപ്പറേറ്ററോട് ലൈറ്റിംഗ് പ്ലാൻ ചോദിക്കുക.'), ('V', 'wide', 'വെളിച്ചം ശരിയായാൽ, ബ്രാൻഡ്\u200c ചിത്രം മിന്നും.')],
 'വെളിച്ചം പ്ലാൻ ചെയ്യൂ\nഫലങ്ങൾ മെച്ചമാകും', topics.CTAS['shoot'][0], theme='crm',
 cap_ml='ബ്രാൻഡ് ഷൂട്ട് ഹൗസ്\u200cബോട്ടിൽ ലൈറ്റിംഗ് പ്ലാൻ ചെയ്യാൻ ഗോൾഡൻ ഓവർ സമയം ചോദിക്കുക. ഓപ്പറേറ്ററോട് വിശദാംശം ചോദിക്കൂ. ഇത് നിങ്ങളുടെ ബ്രാൻഡിന് ഗുണം ചെയ്യും?',
 cap_en='For a brand shoot on a houseboat, ask the operator about the early morning or pre‑sunset golden hour for lighting. This will benefit your brand image.',
 cap_mg='Brand shoot houseboat lighting ask operator golden hour. Ithu brand benefit cheyyum?')

duo('shd008', 'save_the_date', 'A', 'beach', 'സേവ് ദി ഡേറ്റ് ഷൂട്ട്, സമയം എങ്ങനെ?', [('A', 'wide', 'നിഖിലേ, സേവ് ദി ഡേറ്റ് ഷൂട്ട് സമയം തിരക്കാണോ?'), ('V', 'V', 'ദിവ്യേ, എന്താണ് നല്ല സമയം?'), ('A', 'A', 'ഗോൾഡൻ ഓവർ രാവിലെ, സന്ധ്യക്ക് മുൻപേ; ഓപ്പറേറ്ററോട് ഉറപ്പാക്കുക, വാട്ട്സ്ആപ് ൽ എഴുതിക്കോ.'), ('V', 'wide', 'ഇത് നിങ്ങളുടെ സഹോദരന്\u200d ഗൾഫില്\u200d സഹായിക്കും.')],
 'അവന്\u200d ഗൾഫിൽ ഷൂട്ട് ചെയ്യുന്നു\nഇത് അയയ്ക്കൂ, സഹായം ലഭിക്കും', topics.CTAS['shoot'][0], theme='faq',
 cap_ml='സേവ് ദി ഡേറ്റ് ഷൂട്ട് സമയം ഉറപ്പാക്കണം. ഓപ്പറേറ്ററോട് ഗോൾഡൻ ഓവർ സമയത്തെ എഴുതിച്ച് ചോദിക്കുക. ഈ വിവരങ്ങൾ നിങ്ങളുടെ ഗൾഫിലെ സഹോദരന്\u200d에게 അയക്കൂ.',
 cap_en='You need to lock the timing for a save‑the‑date shoot. Ask the operator for the early morning or pre‑sunset golden hour and get it in writing. Send this to your brother in the Gulf.',
 cap_mg='Save the date shoot timing lock cheyyuka. Operator ninn golden hour ariyuka, WhatsApp il confirm cheyyuka. Ithu Gulf brotherinu send cheyy.')

duo('shd009', 'content_creator', 'B', 'balcony', 'എസി ഇല്ലാതെ ഷൂട്ട്, എങ്ങനെ?', [('A', 'wide', 'വിവേക്, ബാല്കണിയിൽ എസി ഇല്ലാതെ ഷൂട്ട് ചൂട്?'), ('V', 'V', 'അമ്മൂ, ഇത് സുഖകരമാക്കാൻ മാർഗം?'), ('A', 'A', 'മൃദു വെളിച്ചം, രാവിലെ ഗോൾഡൻ ഓവർ, ഷാഡോ ഉപയോഗിച്ച് തണുപ്പ് നിലനിർത്തുക.'), ('V', 'wide', 'പ്ലാൻ ചെയ്\u200cതാൽ, താപം പ്രശ്നമാവില്ല.')],
 'മൃദു വെളിച്ചം ഉപയോഗിക്കുക\nതണുപ്പ് ഉറപ്പാക്കൂ', topics.CTAS['shoot'][0], theme='new',
 cap_ml='ബാല്കണിയിൽ എസി ഇല്ലാതെ ഷൂട്ട് ചെയ്യാൻ മൃദു വെളിച്ചം, ഷാഡോ ഉപയോഗിക്കുക. ഗോൾഡൻ ഓവർ സമയം ചോദിക്കുക. ഇതു നിങ്ങളെ സഹായിക്കുമോ?',
 cap_en='To shoot on a balcony without AC, use soft light and shade, and ask about the early morning golden hour. Does this help you?',
 cap_mg='Balcony without AC soft light shade use cheyyuka. Golden hour ask cheyyuka. Ith useful ano?')

duo('sht010', 'family_photos', 'B', 'houseboat', '3 കാര്യങ്ങൾ: ഷൂട്ടിംഗ് സേഫ്റ്റി', [('A', 'wide', 'ബൈജൂ, ഹൗസ്\u200cബോട്ടിൽ ഫാമിലി ഫോട്ടോയിൽ സുരക്ഷ?'), ('V', 'V', 'ലക്ഷ്മീ, എന്താണ് പ്രധാന സുരക്ഷാ മാർഗം?'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ്, കുട്ടികൾക്ക് വലുപ്പം, ഡെക്ക് ചുറ്റും ശ്രദ്ധ'), ('V', 'wide', 'സുരക്ഷ ഉറപ്പാക്കുക, സന്തോഷം ഉറപ്പാകും.')],
 'ലൈഫ് ജാക്കറ്റ് ധരിക്കുക\nകുടുംബം സന്തോഷം', topics.CTAS['shoot'][0], theme='tip',
 cap_ml='ഹൗസ്\u200cബോട്ടിൽ ഫാമിലി ഫോട്ടോയ്ക്ക് സുരക്ഷ ഉറപ്പാക്കാൻ ലൈഫ് ജാക്കറ്റ്, കുട്ടികളുടെ വലുപ്പം, ഡെക്ക് സുരക്ഷ. ഇത് നിങ്ങളുടെ കുടുംബം സന്തോഷത്തോടെ ഷൂട്ട് ചെയ്യാൻ സഹായിക്കും?',
 cap_en='For family photos on a houseboat, ensure everyone wears a life jacket, kids get the right size, and keep the deck safe. Will this help your family enjoy the shoot?',
 cap_mg='Family photo houseboat safety life jacket, kids size, deck safe. Ith help ano?')

