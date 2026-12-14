# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd164', 'seafood_lover', 'A', 'houseboat', 'ഹൗസ്ബോട്ടിൽ കരിമീൻ ഉറപ്പായും കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, അലപ്പുഴ യാത്രയിൽ കരിമീൻ കഴിക്കണമെന്ന് വലിയ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും കരിമീൻ ഉണ്ടാകുമെന്ന് ഉറപ്പില്ലല്ലോ?'), ('A', 'A', 'ഇല്ല, മെനു ഓരോ ബോട്ടിലും വ്യത്യസ്തമായിരിക്കും. ബുക്കിംഗിന് മുൻപ് ചോദിക്കണം.'), ('V', 'wide', 'എന്തൊക്കെ മീൽസ് ഉണ്ടെന്ന് വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നത് നന്നായിരിക്കും.')],
 'മെനു ചോദിച്ചു ഉറപ്പാക്കൂ\nയാത്ര കളറാക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='അലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ കരിമീൻ കഴിക്കാൻ ആഗ്രഹമുണ്ടോ? ഓരോ ബോട്ടിലും നൽകുന്ന ഭക്ഷണം വ്യത്യസ്തമാണ്. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് മെനു ചോദിച്ചു മനസ്സിലാക്കാൻ മറക്കരുത്. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Planning to try Karimeen on an Alleppey houseboat? Menus vary by boat, so always confirm the dishes before booking. What is your favorite backwater dish?',
 cap_mg='Alleppey houseboat-il karimeen kittumo? Menu oro boat-ilum vyathyastham aanu. Booking-nu munpu menu chodichu urappikkaan marakkalle. Food ennu comment cheyyu.')

duo('fdd165', 'first_kerala_meal', 'B', 'jetty', 'ഹൗസ്ബോട്ടിൽ എന്തൊക്കെ ഭക്ഷണം\nലഭിക്കുമെന്ന് അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, ഹൗസ്ബോട്ടിൽ മൂന്ന് നേരത്തെ ഭക്ഷണവും ഉൾപ്പെടുമോ?'), ('V', 'V', 'ഫാത്തിമാ, സാധാരണയായി കേരള ഊണും ചായയും പലഹാരവുമാണ് ഉണ്ടാകാറുള്ളത്.'), ('A', 'A', 'പക്ഷേ ഓരോ ബോട്ടിലും ഇത് മാറും, അതിനാൽ ലിസ്റ്റ് ചോദിക്കണം.'), ('V', 'wide', 'ഏതൊക്കെ മീൽസ് ഉണ്ടെന്ന് വാട്സാപ്പിൽ മെസേജ് വാങ്ങി വെക്കുന്നത് നല്ലതാണ്.')],
 'മെനു ലിസ്റ്റ്\nവാട്സാപ്പിൽ വാങ്ങൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='അലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിലെ ഭക്ഷണത്തെക്കുറിച്ച് പലർക്കും സംശയമുണ്ട്. സാധാരണ കേരള വിഭവങ്ങളാണ് ഉണ്ടാകാറുള്ളത്. നിങ്ങളുടെ യാത്രയ്ക്ക് മുൻപ് മെനു കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en="Wondering what's on the menu for your Alleppey houseboat cruise? While traditional Kerala meals are common, always get the specific menu in writing before booking.",
 cap_mg='Houseboat-il enthokke food kittum? Kerala meals aanu pathivu, pakshe oro boat-ilum vyathyasamaanu. Ningal menu chodichu urappikkoo.')

