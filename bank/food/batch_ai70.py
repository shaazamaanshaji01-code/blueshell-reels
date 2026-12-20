# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd330', 'veg_family', 'B', 'jetty', 'വെജിറ്റേറിയൻ ഫാമിലിക്ക്\nബോട്ടിൽ ഭക്ഷണം ലഭിക്കുമോ?', [('A', 'wide', 'അജ്മലേ, ഞങ്ങൾ വെജിറ്റേറിയൻ മാത്രമാണ് കഴിക്കുന്നത്, ബോട്ടിൽ അതിനുള്ള സൗകര്യമുണ്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, തീർച്ചയായും, വെജിറ്റേറിയൻ ഭക്ഷണം മാത്രമായി നൽകുന്ന ബോട്ടുകൾ ലഭ്യമാണ്.'), ('A', 'A', 'നോൺ വെജ് വിളമ്പുന്ന അതേ പാത്രങ്ങൾ തന്നെയായിരിക്കുമോ ഉപയോഗിക്കുക?'), ('V', 'wide', 'ചിലർക്ക് അത്തരം നിബന്ധനകൾ ഉണ്ടാകാം, അത് നേരത്തെ ബോട്ടിൽ പറയണം.'), ('V', 'V', 'ശുദ്ധമായ വെജിറ്റേറിയൻ മെനു വേണമെന്ന് വാട്സാപ്പിൽ എഴുതി ചോദിക്കുക.'), ('A', 'wide', 'അത് നന്നായി, ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ ഈ കാര്യം വ്യക്തമാക്കാം.')],
 'വെജ് മെനു\nനേരത്തെ അറിയിക്കുക', topics.CTAS['food'][0], theme='faq',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബങ്ങൾ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് നിങ്ങളുടെ താല്പര്യം ബോട്ടിൽ അറിയിക്കുക. വെജ് ഭക്ഷണം മാത്രമുള്ള പാക്കേജുകൾ ലഭ്യമാണോ?',
 cap_en='Tips for vegetarian families planning an Alleppey houseboat cruise. Make sure to communicate your dietary needs before booking. Do you prefer pure veg boats?',
 cap_mg='Veg family-kku Alleppey houseboat-il food engine? Booking samayathu veg menu urappu varuthuka. Ningal veg aano?')

duo('fdd332', 'special_diet', 'B', 'ferry', 'അലർജി ഉള്ളവർ\nഭക്ഷണം ശ്രദ്ധിക്കണോ?', [('A', 'wide', 'ടോണീ, എനിക്ക് ചില ഭക്ഷണങ്ങളോട് അലർജിയുണ്ട്, ബോട്ടിൽ അത് ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'മീരേ, ഒരിക്കലുമില്ല, പക്ഷേ നിങ്ങളുടെ അലർജിയെക്കുറിച്ച് നേരത്തെ അറിയിക്കണം.'), ('A', 'A', 'ബുക്ക് ചെയ്ത ശേഷം പറഞ്ഞാൽ മതിയോ?'), ('V', 'wide', 'അല്ല, ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് തന്നെ ഇക്കാര്യം സംസാരിക്കണം.'), ('V', 'V', 'ചില ചേരുവകൾ ഒഴിവാക്കാൻ അവർക്ക് സമയം ആവശ്യമായി വരും.'), ('A', 'wide', 'എന്റെ അലർജി ലിസ്റ്റ് ഞാൻ ഇപ്പോൾ തന്നെ അവർക്ക് അയക്കാം.')],
 'അലർജി വിവരങ്ങൾ\nനേരത്തെ നൽകുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജി ഉള്ളവർ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ പ്രത്യേക ശ്രദ്ധ നൽകണം. ബുക്കിംഗ് സമയത്ത് തന്നെ നിങ്ങളുടെ ആവശ്യങ്ങൾ അറിയിക്കുക. നിങ്ങൾക്ക് ഏതെങ്കിലും ഭക്ഷണത്തോട് അലർജി ഉണ്ടോ?',
 cap_en='Important food safety tips for people with allergies planning an Alleppey houseboat trip. Communicate your dietary restrictions early. Do you have any food allergies?',
 cap_mg='Food allergy ullavar houseboat-il dharalam shradhikkanam. Booking samayathu thanne karyangal parayuka. Food allergy ningalkku undo?')

duo('fdd333', 'seafood_lover', 'A', 'beach', 'സീഫുഡ് ഇഷ്ടപ്പെടുന്നവർക്ക്\nഈ വീഡിയോ അയക്കൂ', [('A', 'wide', 'നിഖിലേ, നല്ല മീൻ വിഭവങ്ങൾ കിട്ടുന്ന ബോട്ടുകൾ എങ്ങനെ കണ്ടുപിടിക്കാം?'), ('V', 'V', 'ദിവ്യേ, എല്ലാ ബോട്ടിലും ഒരേ മീൻ ആയിരിക്കില്ല, മെനു ചോദിച്ചു ഉറപ്പിക്കുക.'), ('A', 'A', 'കൂടുതൽ മീൻ വിഭവങ്ങൾ വേണമെങ്കിൽ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'ചില ബോട്ടുകളിൽ അധിക വിഭവങ്ങൾ ആവശ്യപ്പെടാൻ സൗകര്യമുണ്ടാകും.'), ('V', 'V', 'അത് ബുക്കിംഗ് സമയത്ത് തന്നെ ചോദിച്ചു ഉറപ്പു വരുത്തണം.'), ('A', 'wide', 'എന്റെ ഈ സുഹൃത്തിന് സീഫുഡ് വലിയ ഇഷ്ടമാണ്, അവന് ഇത് അയക്കാം.')],
 'സീഫുഡ് ഇഷ്ടമുള്ള\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിലെ മീൻ വിഭവങ്ങളെക്കുറിച്ച് അറിയാൻ ഈ വീഡിയോ കാണൂ. സീഫുഡ് ഇഷ്ടപ്പെടുന്ന നിങ്ങളുടെ ആ കൂട്ടുകാരന് ഈ വീഡിയോ ഉടൻ അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning a seafood feast on an Alleppey houseboat? Remember, menus vary by boat. Send this to a friend who loves seafood!',
 cap_mg='Houseboat-il nalla seafood veno? Menu check cheyyan marakkuthe. Seafood ishtamulla aa koottukaaranu ithu ayachu kodukkuka.')

duo('fdt334', 'veg_family', 'B', 'homestay', '3 കാര്യം: വെജ് ഫുഡ്\nബോട്ടിൽ ചോദിക്കാൻ', [('A', 'wide', 'ജോമോനേ, വെജിറ്റേറിയൻ കുടുംബങ്ങൾ ബോട്ടിൽ ഭക്ഷണം ചോദിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ടീനേ, ആദ്യം, ഏതൊക്കെ ഭക്ഷണമാണ് മെനുവിൽ ഉള്ളതെന്ന് ചോദിക്കുക.'), ('V', 'V', 'രണ്ടാമത്, അത് പാകം ചെയ്യുന്ന രീതിയെക്കുറിച്ച് സംസാരിക്കുക.'), ('A', 'wide', 'മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'V', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു ഉറപ്പിക്കുക എന്നതാണ്.'), ('A', 'wide', 'ശരിയാണ്, ഇങ്ങനെ ചെയ്താൽ കൺഫ്യൂഷൻ ഒഴിവാക്കാം.')],
 'മെനു വാട്സാപ്പിൽ\nഉറപ്പിക്കുക', topics.CTAS['food'][0], theme='tip',
 cap_ml='വെജിറ്റേറിയൻ കുടുംബങ്ങൾ ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ ഭക്ഷണം സുരക്ഷിതമാണെന്ന് ഉറപ്പാക്കാൻ ഇത് സഹായിക്കും. നിങ്ങൾ വെജ് ആണോ?',
 cap_en='3 essential food tips for vegetarian families booking an Alleppey houseboat. Ensure your meal preferences are met by following these steps. Are you a vegetarian?',
 cap_mg='Veg family houseboat-il food chodikkumbol ee 3 karyam shradhikkanam. WhatsApp-il menu urappikkaam. Ningal veg aano?')

