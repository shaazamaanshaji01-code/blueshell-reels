# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd141', 'day_trip', 'B', 'jetty', 'രാവിലെ ഷിക്കാര കഴിഞ്ഞ്\nഓവർനൈറ്റ് ബോട്ട് ട്രിപ്പ്', [('A', 'wide', 'അജ്മലേ, രാവിലെ ചെറിയ ബോട്ടിൽ കറങ്ങാം.'), ('V', 'V', 'ഫാത്തിമാ, അതിന് ശേഷം വലിയ ബോട്ടിൽ കയറാമോ?'), ('A', 'A', 'രണ്ടും ഒരുമിച്ച് പ്ലാൻ ചെയ്യാൻ പറ്റും.'), ('V', 'wide', 'ആദ്യം സമയം ചോദിച്ച് ഉറപ്പിക്കുക.')],
 'രണ്ട് യാത്രകളും ഒരുമിച്ച്\nആസ്വദിക്കാൻ നോക്കൂ.', topics.CTAS['shikara'][0], theme='new',
 cap_ml='രാവിലെ ചെറിയ ഷിക്കാര യാത്രയും പിന്നീട് വലിയ ഹൗസ്ബോട്ട് യാത്രയും ഒരുമിച്ച് പ്ലാൻ ചെയ്യാം. ബോർഡിങ് പോയിന്റും സമയവും മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ യാത്ര ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='You can plan a morning shikara ride followed by an overnight houseboat trip. Always confirm the boarding point and timings in advance. Send this to a friend planning a trip.',
 cap_mg='Raavile cheriya shikara yatra pinne valiya houseboat yatra orumichu plan cheyyam. Boarding pointum samayavum munkootti chodichariyuka.')

duo('skd142', 'budget_visitor', 'A', 'houseboat', 'യാത്രയ്ക്ക് മുൻപ് ബോർഡിങ് പോയിന്റ്\nകൃത്യമായി ചോദിച്ചോ?', [('A', 'wide', 'ബൈജൂ, സ്ഥലം മാറിയെന്ന് അവസാന നിമിഷം അറിയാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, പിന്നെ എന്ത് ചെയ്യും എന്ന് ആശങ്കപ്പെടും.'), ('A', 'A', 'ആദ്യം തന്നെ ബോർഡിങ് പോയിന്റ് ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'ബോർഡിങ് പോയിന്റ് കൃത്യമായി\nചോദിച്ച് ഉറപ്പിക്കുക.', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='യാത്രയ്ക്ക് മുൻപ് ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന് കൃത്യമായി ചോദിച്ചറിയണം. അവസാന നിമിഷത്തെ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.',
 cap_en='Always confirm the exact boarding point before your trip to avoid last-minute confusion. Get it in writing on WhatsApp. Send this to someone who needs to know this.',
 cap_mg='Yatrakku munpu boarding point eadannu krithyamayi chodichariyanam. Avasana nimishathe aashayakuzhappam ozhivaakkan ithu sahayamakum.')

duo('skd145', 'day_trip', 'B', 'jetty', 'യാത്രയ്ക്ക് മുൻപ് എല്ലാ\nകാര്യങ്ങളും എഴുതി ചോദിക്കൂ', [('A', 'wide', 'അജ്മലേ, വാക്കാൽ പറഞ്ഞത് പിന്നീട് മാറിയാലോ?'), ('V', 'V', 'ഫാത്തിമാ, സംശയങ്ങൾ എങ്ങനെ തീർക്കണം?'), ('A', 'A', 'എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'എഴുതി ലഭിക്കുന്നത് സുരക്ഷിതമാണ്.')],
 'എല്ലാ വിവരങ്ങളും എഴുതി\nവാങ്ങി സൂക്ഷിക്കുക.', topics.CTAS['shikara'][0], theme='new',
 cap_ml='യാത്രയുമായി ബന്ധപ്പെട്ട കാര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക. അവസാന നിമിഷത്തെ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം യാത്ര പോകുന്നവരുമായി പങ്കുവെക്കൂ.',
 cap_en='Get all trip details in writing on WhatsApp. This helps avoid last-minute confusion. Share this information with those travelling.',
 cap_mg='Yatrayumayi bandhappetta karyangal whatsappil ezhuthi chodichu vaanguka. Avasana nimishathe aashayakuzhappam ozhivaakkan ithu sahayamakum.')

