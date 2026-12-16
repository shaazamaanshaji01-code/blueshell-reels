# food: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdt211', 'special_diet', 'A', 'home', '3 കാര്യം: ബോട്ടിലെ ഫുഡ് അറിയാൻ', [('A', 'wide', 'അരുണേ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ഭക്ഷണ കാര്യത്തിൽ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, മൂന്ന് കാര്യങ്ങൾ പ്രധാനമായും ചോദിച്ച് മനസ്സിലാക്കണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'ഒന്നാമത്, ഏതൊക്കെ ഭക്ഷണങ്ങളാണ് ഉൾപ്പെട്ടിരിക്കുന്നത് എന്ന് ചോദിക്കുക.'), ('V', 'V', 'രണ്ടാമത് അലർജിയോ ഭക്ഷണ നിയന്ത്രണമോ ഉണ്ടെങ്കിൽ നേരത്തെ അറിയിക്കുക. മൂന്നാമത് മെനു വാട്സ്ആപ്പിൽ വാങ്ങുക.'), ('A', 'wide', 'ഇത് നന്നായി, ബുക്കിങ്ങിന് മുൻപ് തന്നെ ഇതെല്ലാം ചോദിക്കാം!')],
 'ഭക്ഷണ വിവരങ്ങൾ\nമെസ്സേജിൽ വാങ്ങൂ', topics.CTAS['food'][0], theme='tip',
 cap_ml='ഹൗസ്ബോട്ട് ബുക്കിങ്ങിന് മുൻപ് ഭക്ഷണത്തെക്കുറിച്ച് ഈ 3 കാര്യങ്ങൾ ചോദിക്കാൻ മറക്കരുത്. നിങ്ങളുടെ ആവശ്യങ്ങൾ വാട്സ്ആപ്പിൽ ചോദിച്ചു ഉറപ്പാക്കുക. കൂടുതൽ അറിയാൻ ചോദ്യങ്ങൾ പങ്കുവെക്കൂ?',
 cap_en="Don't forget to ask these 3 things about food before booking your houseboat trip. Confirm all options on WhatsApp. Do you have any questions for your trip?",
 cap_mg='Houseboat booking-nu munpu food-ne kurichu ee 3 karyam choodikkaam. WhatsApp-il clear aakki vaangoo. Ningalkku enthenkilum choodikkaan undo?')

duo('fdd213', 'first_kerala_meal', 'B', 'jetty', 'ആദ്യമായി ബോട്ടിൽ കേരള ഊണ്?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ ആദ്യമായിട്ടാണ് കയറുന്നത്. അവിടെ എന്തൊക്കെ ഫുഡ് കിട്ടും?'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണയായി ചോറും കറികളും മീൻ ഫ്രൈയും ഉൾപ്പെടുന്ന കേരള ഊണാണ് നൽകുന്നത്.'), ('A', 'A', 'എല്ലാ ബോട്ടിലും ഇതേ ഭക്ഷണം തന്നെയാണോ?'), ('V', 'wide', 'ഇല്ല, വിഭവങ്ങളും ഭക്ഷണ സമയങ്ങളും ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും.'), ('V', 'V', 'അതുകൊണ്ട് ഏതൊക്കെ ഭക്ഷണമുണ്ടെന്ന് ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ വാട്സ്ആപ്പിൽ ചോദിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, മെനു എന്താണെന്ന് ചോദിച്ചിട്ട് തന്നെ ബുക്ക് ചെയ്യാം!')],
 'ബോട്ടിലെ മെനു\nചോദിച്ചു മനസ്സിലാക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിലെ ഭക്ഷണത്തെക്കുറിച്ച് ആശയക്കുഴപ്പമുണ്ടോ? ഓരോ ബോട്ടിലും മെനുവും നൽകുന്ന സമയവും വ്യത്യസ്തമാണ്. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് വാട്സ്ആപ്പിൽ വ്യക്തമായി ചോദിക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ?',
 cap_en='Confused about meals served on a houseboat? Menus and timings vary between boats. Always confirm meal details via WhatsApp before booking. What would you like to ask?',
 cap_mg='Houseboat-ile food enthokke aane samshayam undo? Each boat-il menu maaraam. Booking-nu munpu WhatsApp-il choodikkaam. Ningalude doubt comment cheyyoo.')
