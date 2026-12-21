# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd372', 'veg_family', 'A', 'houseboat', 'ഹൗസ്ബോട്ടിൽ വെജ് ഫാമിലിക്ക്\nഭക്ഷണം കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ ഞങ്ങളെപ്പോലെ വെജ് മാത്രം കഴിക്കുന്നവർക്ക് ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഒരിക്കലുമില്ല, വെജിറ്റേറിയൻ ഫാമിലികൾക്ക് മാത്രമായി പ്രത്യേക മെനു മിക്ക ബോട്ടുകളിലും ഉണ്ടാകും.'), ('A', 'A', 'അത് നേരത്തെ പറയണോ അതോ അവിടെ ചെന്നിട്ട് മതിയോ?'), ('V', 'wide', 'ബുക്ക് ചെയ്യുന്ന സമയത്ത് തന്നെ വെജ് ആണെന്ന കാര്യം പ്രത്യേകം പറയണം.'), ('V', 'V', 'എന്തൊക്കെ വിഭവങ്ങൾ ഉണ്ടാകുമെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങി ഉറപ്പിക്കുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'ശരിയാണ്, എങ്കിൽ മെനു നേരത്തെ ചോദിച്ചു വാങ്ങാം.')],
 'വെജ് മെനു നേരത്തെ\nവാട്സാപ്പിൽ ചോദിക്കുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ വെജിറ്റേറിയൻ ഭക്ഷണത്തെക്കുറിച്ച് ആശങ്കയുണ്ടോ? ബുക്കിംഗിന് മുൻപ് മെനു ചോദിച്ചു മനസ്സിലാക്കാം. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Worried about veg food on a houseboat? Always ask for the menu before booking. Want to know more?',
 cap_mg='Houseboat-il veg food kittumo ennu aalochichu vishamikenda. Booking-nu munpu menu chodichu urappikkaam. Kooduthal ariyanam ennundo?')

duo('fdd373', 'seafood_lover', 'A', 'jetty', 'ഹൗസ്ബോട്ട് യാത്രയിൽ കരിമീൻ\nഉണ്ടാകുമെന്ന് ഉറപ്പാണോ?', [('A', 'wide', 'അജ്മലേ, ആലപ്പുഴ ബോട്ടിൽ പോകുമ്പോൾ കരിമീൻ ഫ്രൈ കഴിക്കാൻ പറ്റുമെന്ന് ഉറപ്പാണോ?'), ('V', 'V', 'ഫാത്തിമാ, കരിമീൻ കേരള ഊണിന്റെ ഭാഗമാണ്, പക്ഷേ എല്ലാ ബോട്ടിലും എല്ലാ ദിവസവും ഇത് ഉണ്ടാകണമെന്നില്ല.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? അത് നേരത്തെ അറിയാൻ പറ്റില്ലേ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലെയും മെനു വ്യത്യസ്തമായിരിക്കും, അതുകൊണ്ട് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'നിങ്ങൾക്ക് പ്രത്യേക ഡിഷ് വേണമെങ്കിൽ അത് നേരത്തെ അറിയിച്ച് വാട്സാപ്പിൽ ഉറപ്പ് വാങ്ങുക.'), ('A', 'wide', 'അതാണ് നല്ലത്, മെനു എഴുതി വാങ്ങിയാൽ പേടിക്കണ്ടല്ലോ.')],
 'ഇഷ്ടപ്പെട്ട ഡിഷ് ഉണ്ടെന്ന്\nനേരത്തെ ഉറപ്പാക്കുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='നിങ്ങൾക്ക് ഇഷ്ടപ്പെട്ട വിഭവം ഹൗസ്ബോട്ടിൽ ലഭിക്കുമെന്ന് എങ്ങനെ ഉറപ്പാക്കാം? മെനുവിനെക്കുറിച്ച് കൃത്യമായി ചോദിക്കൂ. സംശയമുണ്ടോ?',
 cap_en='How to ensure your favorite seafood is on the houseboat menu? Ask the operator clearly. Any doubts?',
 cap_mg='Houseboat-il karimeen undakumennu engane urappikkaam? Menu-ne kurichu munkootti chodikkoo. Samshayam undo?')
