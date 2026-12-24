import json
T="""It was long after midnight when the pond began to sing.|Not croak, not splash. Sing.
A thin, falling whistle, like a bird that had swallowed a flute.|And there are no birds on a frozen pond at night.
Eli sat straight up in bed.|There it was again. Pew. Pew. Peeeew.
Someone is under there, he whispered.|Someone is stuck under the ice, and they are calling.
He had one boot on before Agnes caught him at the door.|Where do you think you are going, she asked, with one boot?
To the pond, said Eli. We have to break the ice and let them out.|Agnes did not laugh. She took down the big lantern and woke Thomas.
At the edge of the pond, Thomas held out his arm like a gate.|This is where our feet stop, he said.
Ice can be thick in one place and as thin as a biscuit in another.|And from above, they can look exactly the same.
Nobody walks on a pond unless a grown-up who knows ice has tested it.|Not for a ball, not for a hat, and not even for a friend.
If a friend does fall through, you shout for help, and you reach with something long.|A branch, a scarf, a ladder. Never your own two feet.
So they stood on the bank and listened.|The pond was silent for so long that Eli's nose began to hurt with cold.
Then Biscuit sneezed.|And still the pond said nothing at all.
Thomas bent down and chose a very small pebble.|Watch with your ears, he said, and he sent it skating across the ice.
Pew, pew, peeew!|The pond sang it back, exactly as before.
Eli's mouth fell open.|The pebble did that?
The pebble only knocked, said Thomas. The ice did the singing.|Frozen water is stretched across the pond like the skin of a drum.
When something strikes it, a shiver runs through the ice.|That shiver is made of many sounds at once, some high and some low.
In thin ice, the high ones travel faster than the low ones.|So the high notes reach your ear first, and the low notes come running after.
That is why you hear a whistle that slides downward.|One knock goes in, and a whole tune comes out.
But nobody was throwing pebbles at midnight, said Eli.|Who knocked, then?
Thomas pointed up at the clear black sky.|There are no clouds tonight, he said, so the warmth of the day has flown away.
As ice grows colder, it shrinks a little.|It cannot shrink without pulling on itself, and at last it cracks.
Each tiny crack is a knock.|The night itself was playing the pond.
Eli was quiet for a moment.|Then he asked the question that had been worrying him most.
What about the fish?|If the top is frozen hard, are they frozen too?
No, said Agnes, and she drew a pond in the snow with a stick.|Water does something very strange, and fish are thankful for it.
Most things grow heavier for their size the colder they get.|Water does too, but only down to about four degrees.
Colder than that, it grows lighter again, and floats up to the top.|So the coldest water sits above, and that is where the ice begins.
Ice floats as well, because of those rings of six.|They leave little empty spaces, so ice takes up more room than water.
And down at the bottom, the water stays a little above freezing.|A quiet, dark bedroom for fish and frogs.
The fish move slowly there, and hardly need to eat.|They are waiting for spring, just like us.
But the ice has another use, said Thomas.|Sound runs through ice far faster than it runs through air, about ten times faster.
Put your ear to the little jetty post, he said.|Eli heard the crack before he heard it, first through the wood, then through the air.
On the way home, he did not say anything for a long time.|Then he said, I would have walked out there.
Yes, said Thomas. Because you wanted to help somebody.|That is a good reason to be quick. It is also the best reason to stop and think.
Agnes warmed milk, and Biscuit fell asleep on the one boot.|And outside, the pond went on singing to nobody.
In the morning, Eli found a glass bottle he had left full of water on the step.|It was split from top to bottom.
Nobody had dropped it. Nobody had touched it.|So what had broken it?
You already know the clue, said Agnes, smiling over her cup.|Think about those little spaces in the rings of six.
Can you solve it, detective?|Tell us what happened to the bottle."""
L=[l.split('|') for l in T.split('\n')]
json.dump(L,open('lines.json','w'))
print(len(L),sum(len(x.split()) for l in L for x in l))
