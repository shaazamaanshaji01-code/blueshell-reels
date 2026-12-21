# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd323', 'elders_trip', 'A', 'jetty', 'അമ്മച്ചിക്ക് ഘബ് കടക്കാൻ സഹായം വേണോ?', [('A', 'wide', 'അജ്മലേ, അമ്മച്ചിക്ക് കാൽ വേദനയുണ്ട്. ഘബ് കടക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ദൂരം ചോദിക്കൂ. സ്റ്റെപ്പ് സഹകരണം വേണോ എന്ന് അറിയിക്കൂ.'), ('A', 'A', 'ബോട്ടിൽ കയറുന്നത് എങ്ങനെ സുഗമമാക്കാം?'), ('V', 'wide', 'കയറാൻ സഹായം വേണോ എന്ന് മുൻപ് ചോദിച്ചാൽ മാത്രം ഇത് തെളിഞ്ഞത്.'), ('V', 'V', 'ഇത് വാട്ട്സാപ്പിൽ ടെക്സ്റ്റ് ആയി കിട്ടിയാൽ മാത്രം സുരക്ഷിതം ഉറപ്പിക്കാം.'), ('A', 'wide', 'ശരി. ഞാൻ ഇത് വാട്ട്സാപ്പിൽ ചോദിക്കാം.')],
 'ബോർഡിംഗ് സഹായം ചോദിക്കൂ.\nവാട്ട്സാപ്പിൽ ടെക്സ്റ്റ് ആയി.', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവർക്ക് ഹൗസ്ബോട്ടിലേക്ക് കയറുന്നത് എളുപ്പമാക്കണമെങ്കിൽ ബോർഡിംഗ് സഹായം മുൻപ് ചോദിക്കുക. ഘബ് കടക്കാനുള്ള സൗകര്യം അറിയിക്കുക. നിങ്ങളുടെ പ്രായമായ ബന്ധുവിന് ഇത് അയക്കൂ.',
 cap_en='Make boarding easy for elders by asking for assistance. Clarify the gap between jetty and boat. Send this to an elder who loves traveling.',
 cap_mg='Prayamaavarkku houseboatil karam easy aakkunnathil boarding help mudhup chodikkanam. Gap aduthil sukaram aridik. Njanu prathama bandhuvil ithu ayacc.')

duo('fmt325', 'kids_small', 'B', 'home', '3 കാര്യം: കുട്ടികളുമായോ യാത്ര!', [('A', 'wide', 'അരുണേ, കുട്ടികളുമായി പോകുമ്പോൾ 3 കാര്യം ഏതെല്ലാം?'), ('V', 'V', 'സ്നേഹേ, ഒന്ന്: എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ്. രണ്ട്: എഡ്ജ് അടുത്ത് സൂപ്പർവൈസൻ.'), ('A', 'A', 'മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'മൂന്ന്: കുട്ടികൾക്ക് എരിവുള്ള ഭക്ഷണം വേണ്ട. മൈൽഡ് ഫുഡ് ചോദിക്കൂ.'), ('V', 'V', 'വാട്ട്സാപ്പിൽ ഈ 3 കാര്യം ടെക്സ്റ്റ് ആയി കിട്ടിയാൽ മാത്രം സുരക്ഷിതം ഉറപ്പിക്കാം.'), ('A', 'wide', 'ശരി. ഞാൻ ഇത് ചോദിക്കാം.')],
 'ലൈഫ് ജാക്കറ്റ്, സൂപ്പർവൈസൻ,\nമൈൽഡ് ഫുഡ് എന്നിവ ചോദിക്കൂ.', topics.CTAS['family'][0], theme='tip',
 cap_ml='കുട്ടികളുമായോ ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ 3 കാര്യം പ്രധാനമാണ്. ലൈഫ് ജാക്കറ്റ്, സൂപ്പർവൈസൻ, മൈൽഡ് ഫുഡ്. നിങ്ങൾക്കും ഇത് അറിയാമോ?',
 cap_en='Three things to remember when traveling with kids: life jackets, supervision, and mild food. Do you have these ready?',
 cap_mg='Kuttikalum houseboat trip poyumbol 3 thappu pradhana. Life jacket, supervision, mild food. Nijarkum ithu ariyamo?')

duo('fmd326', 'joint_family', 'B', 'ferry', 'അമ്മച്ചിക്ക് ടോയ്ലറ്റ് ആക്സസ് വേണോ?', [('A', 'wide', 'ടോണീ, അമ്മച്ചിക്ക് ടോയ്ലറ്റ് ആക്സസ് വേണം. എങ്ങനെ ചോദിക്കാം?'), ('V', 'V', 'മീരേ, ബ്രഡ്\u200cറൂമിലേക്കുള്ള ആക്സസ് എളുപ്പമാണോ എന്ന് ചോദിക്കൂ. സ്റ്റെപ്പ് ഉണ്ടോ എന്ന് അറിയിക്കൂ.'), ('A', 'A', 'ബോട്ടിൽ ടോയ്ലറ്റ് എവിടെയാണെന്ന് എങ്ങനെ അറിയും?'), ('V', 'wide', 'ലോക്കേഷൻ ചോദിക്കൂ. പ്രായമായവർക്ക് എളുപ്പത്തിൽ എത്താൻ സൗകര്യം വേണം.'), ('V', 'V', 'വാട്ട്സാപ്പിൽ ടോയ്ലറ്റ് ലോക്കേഷൻ ടെക്സ്റ്റ് ആയി കിട്ടിയാൽ മാത്രം സുരക്ഷിതം ഉറപ്പിക്കാം.'), ('A', 'wide', 'ശരി. ഞാൻ ഇത് ചോദിക്കാം.')],
 'ടോയ്ലറ്റ് ലോക്കേഷൻ ചോദിക്കൂ.\nവാട്ട്സാപ്പിൽ ടെക്സ്റ്റ് ആയി.', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവർക്ക് ഹൗസ്ബോട്ടിൽ ടോയ്ലറ്റ് ആക്സസ് പ്രധാനമാണ്. ലോക്കേഷൻ ചോദിക്കുക. നിങ്ങളുടെ പ്രായമായ ബന്ധുവിന് ഇത് അയക്കൂ.',
 cap_en='Toilet access is crucial for elders on houseboats. Ask about the location and ease of access. Send this to an elder who loves traveling.',
 cap_mg='Prayamaavarkku houseboatil toilet access pradhana. Location chodikkan. Njanu prathama bandhuvil ithu ayacc.')

