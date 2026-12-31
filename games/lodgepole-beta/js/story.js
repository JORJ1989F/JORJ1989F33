// Written for this game. The narrator is invented and never named.
export const INTRO = ['The truck quit at the washout, so you left it there. It took nine trips to carry everything in, and you did most of them at night.', 'You’d picked the spot off a county map with a coffee ring on it. Forest Service land, or BLM, you never did work out which. Ten feet by ten was what you figured you could heat.', 'That was four years ago in May. Nobody’s come. A plane goes over some Thursdays.', 'The dog’s name is Tick. He’s asleep on your good jacket.'];
export const HUNTER = { title: 'A coffee can on the chopping block', body: 'There’s a roll of bandage in it, matches, some coffee twisted up in foil, and a little video camera wrapped in a clean sock. The note is printed in ballpoint, all capitals, very neat.\n\n“CUT YOUR TRAIL LOOKING FOR AN ELK I HIT. DIDN’T MEAN TO FIND YOU. WON’T TELL ANYBODY.\n\nGOT A BUDDY THAT MAKES FILMS. HE’D WANT TO HEAR FROM A MAN LIVING OUT LIKE THIS. JUST SET IT ON THE SHELF AND TALK. BATTERY’S GOOD FOR AGES.\n\nNICE DOG.”' };
export const DIARY = {
  day: [
    [['Spring'], 'So the snow’s coming off the south side of the roof. It let go around six this morning, the whole sheet of it, and I was standing there with the pee bucket.'],
    [['Spring'], 'Ate fireweed. It’s all right. It’s like if asparagus had given up.'],
    [['Spring'], 'There’s a robin that starts at ten to four. I’ve got a wristwatch that doesn’t work and I still know it’s ten to four.'],
    [['Summer'], 'It’s eleven at night and I can still see my hands. I don’t like it. I get more done in winter, if you count sleeping.'],
    [['Summer'], 'Left the door open for the air. Then I got up and shut it. Then I got up again and put the chair on it.'],
    [['Summer'], 'Caught a trout with my shirt today. I’m not going to explain it.'],
    [['Autumn'], 'The trees over the creek went yellow since yesterday. I stood there with the bucket. I had a whole list for today, too.'],
    [['Autumn'], 'Forty-one geese. I counted because the first time I got thirty-nine and it bothered me.'],
    [['Autumn'], 'I need six cords and I’ve got two and a bit. My shoulder’s making a noise like a gate. That’s the news.'],
    [['Winter'], 'Too cold to stand out there and split, so I’ve been splitting indoors. Don’t do that. I put a groove in the floor you could lose a dime in.'],
    [['Winter'], 'The nails pop at night. I know it’s the nails. I’ve told myself it’s the nails about four times since supper.'],
    [null, 'Okay. It’s on. I had something worked out to say while I was cutting wood, and it was pretty good.'],
    [null, 'My hands are split again. I put bacon fat on them and the dog won’t leave me alone.'],
    [null, 'I said “excuse me” to a tree today.'],
    [null, 'Two beans left in the can this morning. I’d have sworn I finished it.'],
    [null, 'I keep waking up in the night with my boots on. I figure I’m just tired.']],
  tick: [
    'He hears stuff before I do and then he looks at me like I should have a plan.',
    'A guy at a gas station in Prineville was giving him away. Free dog. He’d written it on a paper plate.',
    'I talk to him about the wood, mostly. Sometimes the Blazers. He’s got no opinion on the Blazers.',
    'He took a hare clear around the lake today. He came back without it and slept nine hours.',
    'He got in the jerky. I yelled. He went and sat by the door with his back to me until I said sorry.',
    'He’s been scratching at that one ear. I looked and I couldn’t find anything.',
    'He won’t go under the big pine by himself. He’ll go with me. He just won’t go by himself.'],
  them: [
    'My wife’s name was Carol. It still is. She’s in Tualatin.',
    'I should’ve called my foster mom back. She left a message about a chair. She wanted to know if I wanted a chair. That was six years ago.',
    'I worked on the fourth floor for eleven years. If you asked those people about me I think you’d get my parking spot.',
    'I had a dream we were all eating. Nobody said anything in it. Somebody handed me the bread. I was no good till about noon.',
    'I don’t need anybody feeling bad. I’d like it if somebody knew I’d put up a building, though. By myself. It’s got a window.',
    'Hi, Carol. I don’t know who’s got this thing. If it’s a hunter, hi. Tell Carol the dog’s good.'] };
export const LETTERS = [
  [1, 'Carol, I’m not mailing this so I can say what I like. The mailbox is forty miles and I don’t have a stamp. The dog’s good. I built a house. I know how that sounds, you saw the deck I built.'],
  [3, 'The door sticks. The stove cost me two dollars a pound and I haven’t regretted one of them. There’s a lake. In the evening it goes pink and I think, well, she’d say something about that, and then I don’t know what you’d say.'],
  [6, 'You said I was never in the room. I’ve been going over that. I was in the room. I was thinking about how to get out of the room. So I guess you had it right.'],
  [9, 'Something’s wrong out here and I don’t have anybody to tell, so you’re it. I’m not drinking. I’ve locked the door every night this week and it’s been open every morning.'],
  [13, 'If you ever get this, there was a file. You asked me once what was in the envelope from the county and I said it was car stuff. It wasn’t car stuff. I didn’t read it either, if that helps.'],
  [17, 'I’m all right. I think I’m all right. I wanted to put that down in case the next one’s different. Say hi to your mom.']];
export const ENDING = ['The road’s clear as far as the washout. There’s a mailbox at the county line, or there was.', 'You’ve got six letters. It’s two days down and two days back. You could take them. You don’t have to decide it standing up.'];
export const CHAPTERS = [
  { t: 'First things', d: 'Get through today.', g: [['drink', 'Drink clean water'], ['stove', 'Light the stove'], ['pet', 'Say hello to Tick'], ['feed', 'Feed Tick'], ['chop', 'Split firewood at the chopping block'], ['wedge', 'Wedge the chair under the door before dark']] },
  { t: 'Stay ahead of it', d: 'Wood, water, food. Then do it again tomorrow.', g: [['fishd', 'Catch a fish'], ['trapd', 'Trap a hare, or fish in a basket'], ['bow', 'Make a bow and arrows'], ['build', 'Build something out of your notebook'], ['meat', 'Cook something you caught'], ['pile20', 'Stack 20 firewood on the porch'], ['hunter', 'See who’s been in the yard'], ['hid', 'Hide from something']] },
  { t: 'Before the snow', d: 'January’s going to ask what you did in September.', g: [['camera', 'Talk to the camera'], ['deer', 'Bring down a deer'], ['trap5', 'Get something out of five kinds of trap'], ['stew', 'Eat a hot stew or chowder'], ['jerky6', 'Put away 6 dried meat'], ['coat', 'Sew a fur coat'], ['pile50', 'Stack 50 firewood on the porch'], ['jobs10', 'Do ten different odd jobs'], ['camtrap', 'Find out who’s been leaving cameras']] },
  { t: 'The brutal months', d: 'Stay warm. Keep the dog fed. Don’t go out if it knocks.', g: [['winter', 'See winter come in'], ['midwinter', 'Reach the middle of winter'], ['letters3', 'Write three letters'], ['nights30', 'Live through thirty nights']] },
  { t: 'Breakup', d: 'The ice goes out with a lot of noise.', g: [['spring', 'See the ice go out'], ['mail', 'Decide about the letters']] }];
export const DREAD = ['You haven’t heard anybody talk today.', 'You got two cups down. You put one back.', 'You’ve been listening for a car for about a minute before you catch yourself.', 'There was a word for that thing you hang coats on. You had it yesterday.', 'You check the door. You checked it already.', 'You find you’ve been standing at the window. The tea’s cold.'];
export const TICKLINES = ['Tick leans on your leg with his whole weight.', 'Tick sighs like he’s been at work all day.', 'Tick puts his nose under your hand until you do it again.', 'Tick thumps his tail twice and calls that enough.', 'Tick goes through your pockets.', 'Tick sneezes on your hand.', 'He’s warm behind the ears. He’s usually warm behind the ears.'];
