# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt058', 'kids_small', 'B', 'houseboat', '3 കാര്യം:\nകുട്ടികൾക്ക് സുരക്ഷിതമായി\nയാത്ര ചെയ്യാൻ!', [('A', 'wide', 'ബൈജൂ, ചെറിയ കുട്ടികളുമായി പോകുമ്പോൾ\nഎന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ കുട്ടികൾക്കും ലൈഫ്\nജാക്കറ്റ് കിട്ടുമോ?'), ('A', 'A', 'കുട്ടികളുടെ സൈസ് ജാക്കറ്റും\nഭക്ഷണവും ചോദിച്ചു വാങ്ങണം.'), ('V', 'wide', 'സുരക്ഷിതമായ കുടുംബ യാത്രയ്ക്ക്\nഇത് ഓർക്കുക.')],
 'കുട്ടികളുടെ സുരക്ഷയ്ക്കായി\nആദ്യം ചോദിക്കുക', topics.CTAS['family'][0], theme='tip',
 cap_ml='കുട്ടികളുമായി യാത്ര ചെയ്യുമ്പോൾ ആവശ്യമായ ലൈഫ് ജാക്കറ്റും ഭക്ഷണവും മുൻകൂട്ടി ചോദിക്കുക. വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുമല്ലോ. ഈ വിവരങ്ങൾ മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='Ask for kids life jackets and food in advance. Make sure to get confirmation on WhatsApp. Share this useful tip with other families.',
 cap_mg='kutikalumayi yathra cheyumbol aavasyamaya life jackettum bhakshanavum munkootti chodikkuka. whatsappil ezhuthi vangaan sradhikkumallo. ee vivarangal mattulnavarilekkum ethikkoo.')

duo('fmd059', 'elders_trip', 'B', 'jetty', 'പ്രായമായവർക്ക്\nബോട്ടിൽ കയറാൻ\nബുദ്ധിമുട്ടാണോ?', [('A', 'wide', 'അജ്മലേ, അമ്മൂമ്മയ്ക്കും അപ്പൂപ്പനും\nബോട്ടിൽ കയറാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ട് തെയ്യവും\nതമ്മിൽ ഗ്യാപ് ഉണ്ടാകില്ലേ?'), ('A', 'A', 'നടപ്പുവഴികളും കയറുന്ന\nസൗകര്യവും മുൻകൂട്ടി ചോദിക്കൂ.'), ('V', 'wide', 'പ്രായമായവരുടെ യാത്ര\nഎളുപ്പമാക്കാൻ ഇത് സഹായിക്കും.')],
 'പ്രായമായവരുടെ സൗകര്യം\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവരുമായി യാത്ര ചെയ്യുമ്പോൾ കയറാനുള്ള സൗകര്യവും ടോയ്ലറ്റ് സംവിധാനവും ചോദിച്ചറിയുക. വാട്സാപ്പിൽ ഉറപ്പുവരുത്താൻ മറക്കരുത്. പ്രായമായവർക്കൊപ്പമുള്ള യാത്ര എളുപ്പമാക്കാൻ ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check board facilities and toilet access for elders before the trip. Confirm details on WhatsApp. Send this to someone planning a family trip with elders.',
 cap_mg='prayamayavarumayi yathra cheyumbol kayaraanulla saukaryavum toilet samvidanavum chodichariyuka. whatsappil urappuvaruthaan marakkaruth. prayamayavarkkoppamulla yathra eluppamaakkan ithu ayachu kodukkoo.')

duo('fmd061', 'first_family_trip', 'A', 'homestay', 'ആദ്യമായി\nകുടുംബത്തോടൊപ്പം\nബോട്ട് യാത്ര?', [('A', 'wide', 'ജോമോനേ, ആദ്യമായി കുടുംബം ഒന്നിച്ച്\nഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ?'), ('V', 'V', 'ടീനേ, സമയം മാറാൻ സാധ്യത\nഉണ്ടോ?'), ('A', 'A', 'റൂട്ടും സമയവും ഓരോ ബോട്ട്\nഅനുസരിച്ച് മാറാറുണ്ട്.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും ചോദിച്ചു\nമനസ്സിലാക്കുക.')],
 'ആദ്യ യാത്രയിൽ\nഎല്ലാം ചോദിച്ചറിയുക', topics.CTAS['family'][0], theme='new',
 cap_ml='ആദ്യമായി കുടുംബ യാത്ര പോകുമ്പോൾ സമയവും റൂട്ടും മാറാം. അതിനാൽ എല്ലാ കാര്യങ്ങളും മുൻകൂട്ടി ചോദിച്ച് വാട്സാപ്പിൽ ഉറപ്പാക്കുക. ഈ വിവരം മറ്റുള്ളവരുമായി പങ്കുവെക്കൂ.',
 cap_en='First family trips can have varying routes and schedules. Always ask and confirm on WhatsApp. Share this important tip with others.',
 cap_mg='aadhyamaayi kutumba yathra pokumbol samayavum rootum maaram. athinaal ella karyangalum munkootti chodichu whatsappil urappaakkuka. ee vivaram mattulnavarumayi പങ്കുവെക്കൂ.')

duo('fmt064', 'joint_family', 'B', 'houseboat', 'വലിയ കുടുംബ\nയാത്രയിലെ\nവലിയ അമളി!', [('A', 'wide', 'ബൈജൂ, വലിയ കുടുംബത്തോടൊപ്പം\nയാത്ര ചെയ്യുമ്പോൾ എന്ത്?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാവർക്കും സൗകര്യം\nകിട്ടുമോ?'), ('A', 'A', 'ബെഡ്റൂമുകളുടെ എണ്ണവും\nസ്ഥലവും ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'ഈ അമളി ഒഴിവാക്കാൻ\nശ്രദ്ധിക്കൂ.')],
 'ഗൾഫിലുള്ള കൂട്ടുകാരന്\nഈ വീഡിയോ അയക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='വലിയ കുടുംബ യാത്രയ്ക്ക് ഒരുങ്ങുമ്പോൾ ബെഡ്റൂമുകളുടെ എണ്ണവും സൗകര്യങ്ങളും കൃത്യമായി ചോദിക്കുക. വാട്സാപ്പിൽ ഇത് എഴുതി വാങ്ങുക. ഗൾഫിലുള്ള സുഹൃത്ത് പുതിയ യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടെങ്കിൽ ഈ വീഡിയോ അദ്ദേഹത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When planning a large family trip, confirm bedroom count and facilities. Get it in writing on WhatsApp. Send this video to your brother in the Gulf who is planning a trip.',
 cap_mg='valiya kutumba yathrakyu orungumbol bedroomkalude ennavum saukaryangalum krutyamaayi chodikkuka. whatsappil ithu ezhuthi vanguka. gulfulla suhruthu puthiya yathra plan cheyyunnenkil ee video adhethathinnu ayachu kodukkoo.')

