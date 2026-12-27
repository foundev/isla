// Isla Bochinche: content tables
const GOODS={
 maize:{n:'Maize',p:13,food:1,c:'#f3c33c'},banana:{n:'Bananas',p:24,food:1,c:'#ffe14d'},fish:{n:'Fish',p:20,food:1,c:'#9fd3e0'},
 sugar:{n:'Sugar cane',p:36,c:'#c7e08a'},tobacco:{n:'Tobacco',p:50,c:'#a8763c'},coffee:{n:'Coffee',p:56,c:'#8a4b2c'},
 beef:{n:'Beef',p:27,food:1,c:'#c8685a'},canned:{n:'Tinned goods',p:74,c:'#8fb4c8'},planks:{n:'Planks',p:58,c:'#d9b57c'},furniture:{n:'Furniture',p:172,c:'#8a4a28'},copperware:{n:'Copperware',p:165,c:'#d2783c'},
 logs:{n:'Timber',p:22,c:'#b98a4e'},ore:{n:'Copper ore',p:54,c:'#d2693c'},rum:{n:'Rum',p:125,c:'#e08a3a'},cigars:{n:'Cigars',p:185,c:'#8c5a34'}};
const CROPS=['maize','banana','sugar','tobacco','coffee'];
const CATS=[['homes','Homes'],['land','Land and sea'],['industry','Industry'],['care','Services'],['fun','Leisure'],['works','Works and transport'],['state','State'],['pretty','Beauty']];
// n footprint, jobs, wage, edu needed, up = upkeep per month, q = quality
const BLD={
 palace:{name:'Government House',n:5,cost:0,jobs:2,wage:14,up:20,beauty:6,d:'Your residence, your office and the only balcony on the island worth speaking from.'},
 dock:{name:'Harbour',n:4,cost:0,jobs:3,wage:9,up:10,d:'Freighters call every three months and buy everything stacked on the quay.'},
 depot:{name:"Hauliers' depot",n:2,cat:'works',cost:700,jobs:5,wage:9,up:4,d:'Hauliers push goods from farms to factories, markets and the harbour. Too few of them and crops rot in the yard.'},
 yard:{name:"Builders' yard",n:2,cat:'works',cost:700,jobs:4,wage:10,up:4,d:'Builders walk to every site you mark out. More builders, faster work.'},
 shack:{name:'Shack',n:1,cost:0,cap:3,q:14,beauty:-4,auto:1,d:'Put up overnight by people with nowhere else to sleep.'},
 house:{name:'Cottage',n:2,cat:'homes',cost:500,cap:5,q:64,rent:2,up:1,beauty:2,d:'Painted stucco, a porch and a small garden. Sleeps five.'},
 tenement:{name:'Apartment block',n:3,cat:'homes',cost:1700,cap:18,q:47,rent:1.5,up:6,beauty:-1,d:'Three floors around one stairwell. Sleeps eighteen, comfortably enough.'},
 farm:{name:'Farm',n:2,cat:'land',cost:650,jobs:4,wage:8,up:2,d:'Claims open ground around it as fields. Pick a crop that suits the soil.'},
 wharf:{name:"Fishermen's wharf",n:2,cat:'land',cost:750,jobs:4,wage:8,up:3,out:'fish',rate:.17,coast:1,d:'Must stand at the water. Feeds people and sells the surplus.'},
 logging:{name:'Timber camp',n:2,cat:'land',cost:600,jobs:3,wage:8,up:2,beauty:-3,d:'Fells the trees nearby. The forest grows back, slowly.'},
 mine:{name:'Copper mine',n:3,cat:'land',cost:2200,jobs:6,wage:10,up:10,out:'ore',rate:.105,beauty:-8,pol:8,ore:1,d:'Must be close to a copper seam. Good money and bad air.'},
 distillery:{name:'Rum distillery',n:3,cat:'industry',cost:4200,jobs:6,wage:11,up:16,in:'sugar',out:'rum',rate:.075,beauty:-4,pol:5,d:'Two loads of cane become one of rum, worth nearly four.',smoke:[-.95,.95,2.7]},
 cigar:{name:'Cigar factory',n:3,cat:'industry',cost:4800,jobs:8,wage:11,up:14,in:'tobacco',out:'cigars',rate:.055,pol:1,d:'Rolled by hand while someone reads novels aloud from the platform.'},
 market:{name:'Market',n:2,cat:'care',cost:600,jobs:2,wage:8,up:3,svc:'food',cap:6,q:80,d:'Hauliers stock it from the farms, so people eat close to home.'},
 church:{name:'Church',n:3,cat:'care',cost:2100,jobs:2,wage:11,up:6,svc:'faith',cap:7,q:85,beauty:5,d:'Father Anselmo asks for one the day you land. He will not stop asking.'},
 clinic:{name:'Clinic',n:2,cat:'care',cost:1800,jobs:2,wage:18,edu:1,up:10,svc:'health',cap:5,q:85,d:'Needs schooled staff. Keeps people well and lets them live longer.'},
 school:{name:'School',n:3,cat:'care',cost:2300,jobs:2,wage:17,edu:1,up:8,svc:'school',cap:9,q:85,beauty:2,d:'Children who attend grow up able to take skilled work.'},
 cantina:{name:'Cantina',n:2,cat:'fun',cost:750,jobs:2,wage:8,up:3,svc:'fun',cap:6,q:62,fee:1,d:'Dominoes, a radio, and opinions about you.'},
 theatre:{name:'Picture house',n:3,cat:'fun',cost:3000,jobs:3,wage:11,up:12,svc:'fun',cap:12,q:95,fee:2.5,beauty:3,d:'Two showings a night. The newsreel is yours to edit.'},
 hotel:{name:'Grand hotel',n:3,cat:'fun',cost:6500,jobs:6,wage:11,up:24,rooms:14,rate:11,beauty:3,d:'Fourteen rooms and a pool. Visitors pay for beauty and expect quiet streets.'},
 bungalow:{name:'Beach cabins',n:2,cat:'fun',cost:1300,jobs:2,wage:9,up:5,rooms:4,rate:15,coast:1,beauty:2,d:'Thatched cabins that must stand by the sea. Four guests who pay well.'},
 police:{name:'Police post',n:2,cat:'state',cost:1300,jobs:3,wage:12,up:6,sec:1,d:'Brings crime down. Liberty dips a little too.'},
 garrison:{name:'Garrison',n:3,cat:'state',cost:2800,jobs:6,wage:12,up:14,sec:1.6,d:'Soldiers who will hold the road when rebels come down it. Pay them properly.'},
 radio:{name:'Radio station',n:2,cat:'state',cost:2600,jobs:2,wage:18,edu:1,up:12,d:'Radio Bochinche. Everyone listens, and everyone thinks slightly better of you.'},
 plaza:{name:'Fountain square',n:2,cat:'pretty',cost:700,up:2,beauty:16,svc:'fun',cap:4,q:40,free:1,d:'Benches, flowers and falling water. Free to all.'},
 garden:{name:'Flower garden',n:1,cat:'pretty',cost:80,up:.5,beauty:7,d:'Hibiscus, mostly.'},
 villa:{name:'Villa',n:3,cat:'homes',cost:2400,cap:4,q:90,rent:9,up:8,beauty:5,rich:1,d:'A pool and a view, for schooled people with a good wage. They pay well and expect quiet.'},
 ranch:{name:'Cattle ranch',n:3,cat:'land',cost:950,jobs:3,wage:8,up:4,out:'beef',rate:.1,beauty:1,d:'Any open ground will do, even where nothing else grows. Beef feeds people and sells well.'},
 sawmill:{name:'Sawmill',n:3,cat:'industry',cost:2400,jobs:4,wage:10,up:8,in:'logs',out:'planks',rate:.11,beauty:-4,pol:2,d:'Two loads of timber become one of planks. Sell them, or feed a furniture workshop.'},
 joinery:{name:'Furniture workshop',n:3,cat:'industry',cost:4600,jobs:6,wage:12,up:14,in:'planks',out:'furniture',rate:.06,pw:1,d:'Rocking chairs, mostly. Needs planks and electricity.'},
 cannery:{name:'Cannery',n:3,cat:'industry',cost:3600,jobs:6,wage:10,up:12,in:'fish',out:'canned',rate:.075,beauty:-4,pol:4,pw:1,d:'Tins the fish that the island does not eat. Needs electricity.'},
 smithy:{name:'Coppersmiths',n:3,cat:'industry',cost:5000,jobs:6,wage:12,up:16,in:'ore',out:'copperware',rate:.07,beauty:-3,pol:5,pw:1,d:'Turns ore into pots people abroad hang on walls. Needs electricity.'},
 power:{name:'Power station',n:4,cat:'works',cost:5200,jobs:4,wage:18,edu:1,up:30,beauty:-8,pol:7,reach:9,feeds:12,d:'Lights a wide circle around it and runs twelve buildings when fully staffed. Extend it with pylons.',smoke2:[[-1.1,-1.1,3.1],[-1.1,0,3.1]]},
 pylon:{name:'Pylon',n:1,cat:'works',cost:160,up:1,beauty:-2,reach:7,d:'Carries electricity onward. Must stand inside a lit circle.'},
 airstrip:{name:'Airstrip',n:5,cat:'works',cost:12500,jobs:5,wage:13,up:50,pol:3,beauty:-5,pw:1,d:'Visitors land every month instead of waiting for the freighter, and more of them come. Needs electricity.'},
 lighthouse:{name:'Lighthouse',n:2,cat:'works',cost:1900,jobs:1,wage:10,up:4,coast:1,beauty:9,d:'Freighters pay 4% more for a safe approach, and storms do less harm.'},
 college:{name:'College',n:4,cat:'care',cost:6200,jobs:3,wage:26,edu:2,up:22,svc:'college',cap:9,q:85,beauty:5,pw:1,d:'Schooled adults study here in their spare hours and leave able to run a bank, a ministry or another college.'},
 restaurant:{name:'Restaurant',n:2,cat:'fun',cost:1500,jobs:3,wage:10,up:7,svc:'fun',cap:8,q:76,fee:2.5,beauty:2,d:'Supper on the terrace. Lifts spirits, fills stomachs, and visitors tip.'},
 casino:{name:'Casino',n:3,cat:'fun',cost:7200,jobs:5,wage:13,up:26,svc:'fun',cap:14,q:96,fee:5,pw:1,adult:1,d:'Visitors lose gracefully here. Crime rises, and Father Anselmo has prepared remarks. Needs electricity.'},
 ballpark:{name:'Ball park',n:4,cat:'fun',cost:1900,jobs:2,wage:8,up:6,svc:'fun',cap:24,q:78,fee:.5,beauty:3,d:'Room for a crowd, cheap for everyone. The harbour nine are quietly confident.'},
 kiosk:{name:'Souvenir stall',n:1,cat:'fun',cost:220,jobs:1,wage:8,up:1,svc:'fun',cap:4,q:35,fee:3,tour:1,d:'Coconuts with faces. Only visitors buy them.'},
 bank:{name:'Bank',n:2,cat:'state',cost:3800,jobs:2,wage:26,edu:2,up:14,beauty:2,d:'Your savings earn interest, and the island may borrow much more before anyone panics.'},
 press:{name:'Newspaper',n:2,cat:'state',cost:2100,jobs:3,wage:17,edu:1,up:9,modes:['Print anything','Print kindly','Print my speeches'],md:['Liberty rises. So does criticism.','People think better of you.','People hear a great deal about you. Liberty falls.'],d:'The Bochinche Times. You decide how free it is.'},
 customs:{name:'Immigration office',n:2,cat:'state',cost:1200,jobs:2,wage:15,edu:1,up:6,modes:['Welcome everyone','Schooled people only','Nobody'],md:['Newcomers arrive as they please.','Far fewer arrive, all of them schooled.','The gangway stays up.'],d:'Decides who may stay when a ship comes in.'},
 ministry:{name:'Foreign ministry',n:3,cat:'state',cost:4200,jobs:3,wage:26,edu:2,up:20,beauty:3,d:'Keeps both great powers sweet. Aid grows by a quarter and quarrels fade faster.'},
 prison:{name:'Prison',n:3,cat:'state',cost:3400,jobs:4,wage:13,up:16,beauty:-9,d:'Holds up to ten. Police fill it slowly when crime is high, or you may name names yourself.'},
 botanic:{name:'Botanical garden',n:3,cat:'pretty',cost:2200,jobs:2,wage:9,up:8,beauty:20,svc:'fun',cap:9,q:58,fee:.5,d:'Orchids under glass. The Mangrove Society holds its meetings here.'},
 statue:{name:'Statue',n:1,cat:'pretty',cost:450,beauty:9,d:'A bronze of you, somewhat taller than you.'}};
const FAC=[
 {k:'growers',n:"Growers' Union",who:'Tomasa Quiñones',o:'woman',c:'#7fb53f',cares:'Full plates and decent homes'},
 {k:'harbour',n:'Harbour Club',who:'Evaristo Peña',o:'gent',c:'#ffb72e',cares:'Exports, factories and hotels'},
 {k:'parish',n:'Parish of Santa Marea',who:'Father Anselmo',o:'priest',c:'#d9d2f0',cares:'Churches with staff in them'},
 {k:'garrison',n:'Old Garrison',who:'Major Olmedo',o:'soldier',c:'#b98f5a',cares:'Soldiers, well paid'},
 {k:'lamplight',n:'Lamplight Circle',who:'Inés Valcárcel',o:'woman2',c:'#6fc7d4',cares:'Schools and free speech'},
 {k:'mangrove',n:'Mangrove Society',who:'Old Benicio',o:'farmer',c:'#3fae7a',cares:'Trees, clean air and gardens'}];
const TRAITS=[
 {k:'farmer',n:'Raised on a farm',d:'Crops yield a quarter more. The Growers’ Union trusts you.',o:'farmer'},
 {k:'trader',n:'Ran a shipping office',d:'Export prices are 12% better. The Harbour Club trusts you.',o:'gent'},
 {k:'teacher',n:'Taught school',d:'Schooling is quicker and people start out thinking well of you.',o:'woman2'},
 {k:'officer',n:'Served in the garrison',d:'Soldiers count double. Liberty starts lower.',o:'soldier'}];
const SCN=[
 {k:'years',n:'Twenty years',d:'Hold office from 1952 to 1972. Elections every four years.',goal:'Still in office in January 1972'},
 {k:'rum',n:'The rum fortune',d:'Sell $60,000 of rum and cigars before 1966.',goal:'Sell $60,000 of rum and cigars by 1966'},
 {k:'garden',n:'A good place to live',d:'Reach 130 people with happiness at 65 before 1968.',goal:'130 people at happiness 65 by 1968'},
 {k:'resort',n:'The grand resort',d:'Host 45 visitors at once before 1970.',goal:'45 visitors on the island at once by 1970'},
 {k:'hard',n:'A borrowed island',d:'Ten years, $6,000 of debt, and rifles in the hills.',goal:'Still in office in January 1962, and out of debt'},
 {k:'free',n:'Open island',d:'No deadline, and a fuller treasury.',goal:'No goal. Build what you like'}];
const DEC=[
 {k:'bread',n:'Free meals',mo:1,d:'Everyone eats for nothing. Food needs fall more slowly.',cost:'$2 a person each month'},
 {k:'literacy',n:'Evening classes',mo:1,d:'A few working adults become schooled each year.',cost:'$70 a month'},
 {k:'curfew',n:'Curfew',mo:1,d:'Crime falls sharply. So does liberty.',cost:'$30 a month'},
 {k:'forest',n:'Protect the forest',mo:1,d:'Timber camps stop felling. The Mangrove Society is delighted.',cost:'Free'},
 {k:'closed',n:'Close the harbour to newcomers',mo:1,d:'No immigration while this stands.',cost:'Free'},
 {k:'taxes',n:'Export duty waived',mo:1,d:'You earn 15% less on exports. The Harbour Club warms to you.',cost:'15% of exports'},
 {k:'pension',n:'Old-age pensions',mo:1,d:'Retired people live decently, and their families notice.',cost:'$4 a month for each retired person'},
 {k:'sunday',n:'Sundays off',mo:1,d:'Work slows by a tenth. The Parish glows and everyone breathes out.',cost:'A tenth of output'},
 {k:'clean',n:'Sweep the streets',mo:1,d:'Brooms, paint and stern looks. Beauty rises everywhere.',cost:'$60 a month'},
 {k:'martial',n:'Martial law',mo:1,need:'garrison',d:'No elections while it stands, and little crime. Almost no liberty either. Needs a staffed garrison.',cost:'Your good name'},
 {k:'posters',n:'Travel posters abroad',one:1400,cd:14,d:'For a year, the island looks irresistible.'},
 {k:'relief',n:'Buy food abroad',one:900,cd:4,d:'Seventy loads of maize, delivered to your markets.'},
 {k:'carnival',n:'Hold a carnival',one:1800,cd:18,d:'Three days of drums. Everyone’s spirits rise.'},
 {k:'raise',n:'Raise every wage',one:0,cd:12,d:'All wages up 15%, from today.'},
 {k:'cut',n:'Cut every wage',one:0,cd:12,d:'All wages down 15%. It will be noticed.'},
 {k:'north',n:'Dinner with the Northern Union',one:900,cd:14,d:'The North sends more aid. The East sulks.'},
 {k:'east',n:'Tour of the Eastern Bloc',one:900,cd:14,d:'The East sends more aid. The North sulks.'},
 {k:'amnesty',n:'Amnesty for rebels',one:1200,cd:30,d:'Some come home. The Old Garrison objects.'},
 {k:'slush',n:'Private rainy-day fund',one:1000,cd:6,d:'Move $1,000 to an account abroad. Counts toward your score; people talk.'}];
const NAMES_M='Aurelio,Basilio,Cándido,Demetrio,Eladio,Fulgencio,Gaspar,Horacio,Isidro,Jacinto,Leandro,Macario,Nicanor,Octavio,Porfirio,Ramiro,Saturnino,Teófilo,Ulises,Zacarías,Abel,Rufino,Hilario,Celso'.split(',');
const NAMES_F='Amparo,Brígida,Caridad,Dolores,Elvira,Fidelia,Graciela,Herminia,Imelda,Josefa,Leonor,Milagros,Nieves,Otilia,Paloma,Remedios,Soledad,Trinidad,Ursula,Violeta,Zoraida,Belén,Casilda,Rosaura'.split(',');
const SURN='Alcázar,Barrios,Cepeda,Duarte,Escobedo,Fajardo,Galíndez,Hinojosa,Iriarte,Jaramillo,Lozada,Manrique,Navarrete,Olivares,Pastrana,Quintero,Robledo,Salcedo,Tejada,Urrutia,Villalba,Zambrano,Arocha,Montero'.split(',');
// choice events: cond, title, text, options [label, effect(G), result]
const EVENTS=[
 {k:'film',t:'A film crew writes ahead',o:'gent',x:'A director wants the harbour for a pirate picture. He offers $2,000 and asks that the streets be empty for a week.',opt:[['Take the money',g=>{g.money+=2000;mood(-4)},'The harbour was closed for a week. The parrot got top billing.'],['Only if islanders are the extras',g=>{g.money+=700;mood(6)},'Half the island is in the crowd scene. They will mention it forever.'],['Decline',g=>fac('mangrove',5),'The mangroves stay undisturbed.']]},
 {k:'smug',t:'Boats without lights',o:'hauler',x:'Fishermen report boats landing crates at night on the north beach. The captain sends you an envelope with $1,500 in it.',opt:[['Keep the envelope',g=>{g.money+=1500;g.crimeMod+=12},'You saw nothing. So did everyone else, in detail.'],['Send the police',g=>{g.crimeMod-=6;fac('garrison',6)},'Eleven crates of nylon stockings, now evidence.'],['Tax the crates',g=>{g.money+=600;fac('harbour',5)},'It is the most honest smuggling in the Caribbean.']]},
 {k:'doctor',t:'A ship’s doctor stays behind',o:'gent',x:'She missed her ship on purpose. She would work here if someone paid for her instruments.',opt:[['Pay $400',g=>{g.money-=400;expert(1);need('health',15)},'She has already lectured you about salt.'],['Wish her a good voyage',g=>{},'She left on the next freighter.']]},
 {k:'mural',t:'Someone has painted a wall',o:'woman2',x:'A mural has appeared near the harbour. You are in it. You are a pelican.',opt:[['Leave it up',g=>{g.liberty+=7;fac('lamplight',7)},'It is a good likeness of a pelican.'],['Paint it over',g=>{g.liberty-=6;fac('lamplight',-8);fac('garrison',4)},'A second pelican appeared by morning.']]},
 {k:'price',t:'A blight abroad',o:'gent',x:'Another island has lost its harvest. Buyers are cabling every hour.',opt:[['Hold out for a high price',g=>{for(const k of['coffee','tobacco','sugar'])g.price[k]*=1.45},'Coffee, tobacco and sugar prices jumped.'],['Sell fairly, and say so',g=>{for(const k of['coffee','tobacco','sugar'])g.price[k]*=1.15;g.rel.n+=8;g.rel.e+=8},'Both embassies sent fruit baskets.']]},
 {k:'game',t:'The baseball question',o:'worker',x:'The harbour nine want to play the garrison nine on Sunday morning. Father Anselmo points out what else happens on Sunday morning.',opt:[['Play ball',g=>{mood(7);fac('parish',-7)},'Harbour 6, Garrison 5. Mass was brief.'],['Sunday is for church',g=>{need('faith',18);fac('parish',8);mood(-3)},'The sermon concerned gambling.'],['Play after lunch, and buy the beer ($300)',g=>{g.money-=300;mood(8);fac('parish',3)},'A diplomatic triumph, by your standards.']]},
 {k:'survey',t:'Men with tripods',o:'tourist',x:'The Northern Union would like to measure the island for "weather purposes". They would pay $2,500.',opt:[['Let them measure',g=>{g.money+=2500;g.rel.n+=12;g.rel.e-=14},'They have measured everything but the weather.'],['Send them home',g=>{g.rel.n-=10;g.rel.e+=8;mood(3)},'They left a tripod. Goats use it.']]},
 {k:'tractor',t:'A gift of tractors',o:'worker',x:'The Eastern Bloc has sent four tractors and a photographer.',opt:[['Pose on the tractor',g=>{g.rel.e+=12;g.rel.n-=10;for(const b of g.B)if(b.k=='farm'&&b.done)addStock(b,b.crop,8)},'The harvest came in early. The photograph came out badly.'],['Sell them',g=>{g.money+=1600;g.rel.e-=12},'The photographer was not included in the price.']]},
 {k:'chess',t:'A quiet guest',o:'gent',x:'An Eastern chess master would like to stay a month and play whoever turns up in the square.',opt:[['Welcome him, and play him',g=>{g.rel.e+=9;mood(4)},'You lost in nineteen moves. The crowd was very kind about it.'],['Ask him to teach at the school',g=>{for(const p of g.P)if(p.age>5&&p.age<16)p.sch+=.4;g.rel.e+=4},'The children now think eight moves ahead at bedtime.'],['Politely decline',g=>{g.rel.n+=5},'The Northern ambassador sent a card.']]},
 {k:'orchid',t:'The blue orchid',o:'tourist',x:'A collector has found an orchid no one has named. She offers $1,800 to take every plant home.',opt:[['Sell them',g=>{g.money+=1800;fac('mangrove',-14)},'The hillside is quieter now.'],['One cutting, for $400',g=>{g.money+=400},'It has been named after her aunt.'],['Name it after the island',g=>{fac('mangrove',12);g.adv=(g.adv||0)+6},'Botanists have begun booking rooms.']]},
 {k:'tax',t:'The accountant’s discovery',o:'gent',x:'Your accountant has found $1,200 that belongs to nobody. He has closed the door behind him.',opt:[['Put it in the treasury',g=>{g.money+=1200},'He seemed a little disappointed.'],['Send it to Geneva',g=>{g.slush+=1200;fac('lamplight',-5)},'The accountant has a new hat.'],['Throw a party with it',g=>{mood(9)},'It belonged to everybody after all.']]},
 {k:'pig',t:'The pig on the runway',o:'farmer',x:'The island has no runway. It does have a pig, named Ministro, asleep in the main road. Its owner will not have it moved.',opt:[['Go around the pig',g=>mood(4),'Traffic now goes around the pig.'],['Appoint it to the cabinet',g=>{mood(6);fac('garrison',-4);fac('lamplight',4)},'Ministro is now Minister of Roads. Attendance: perfect.']]}];
