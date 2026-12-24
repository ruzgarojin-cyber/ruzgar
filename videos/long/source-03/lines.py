import json
T="""This morning, a line of tiny footprints crossed the snow.|And right in the middle of the field, it simply stopped.
No footprints going on. None going back.|So where does someone go, when there is nowhere to go?
Eli pressed his nose against Agnes's window.|Last night, he had left cake crumbs on the step, and now every crumb was gone.
I think I fed somebody, he said.|And I think something has happened to them.
Thomas pulled on his boots.|Snow, he said, is a newspaper. Everyone who walks on it writes a story.
But look before you step.|If you walk over the words, you can never read them again.
The first prints by the gate were big and round, with little points in front.|Those points are claws, said Thomas. And the writer is standing right beside you.
Biscuit looked very proud.|A dog's claws stay out all the time, so they usually leave marks.
Next to them ran a neat round print with no claws at all.|A cat, said Eli. But has it forgotten them?
Not at all. A cat keeps its claws tucked away while it walks.|That keeps them sharp, for climbing and for catching.
Further on, a single straight line of prints ran along the hedge.|It looked like an animal with only two legs.
It has four, said Thomas. This is a fox.|It puts each back foot almost exactly where its front foot has just been.
Why would it do that? asked Eli.|Deep snow is hard work. Stepping in your own holes saves strength, and makes less noise.
At last they found the tiny prints from the step.|They went in little jumps, with a thin line dragged between them.
That line is a tail, said Thomas.|Our visitor is a mouse.
Eli followed them, very carefully, across the white field.|Jump, jump, jump. The mouse had been in a hurry.
And then there were no more jumps.|On each side of the last print lay a fan of long, soft lines.
Eli knew what they were before anyone spoke.|Wings.
An owl, said Thomas quietly. It hunts when we are asleep.|And the mouse would never have heard it coming.
Why not? Wings are noisy.|Not an owl's. The front edge of its feathers has tiny teeth, like a comb.
The back edge is as soft as a fringe.|Together, they break up the rushing air, so the owl flies almost without a sound.
Eli's chin began to tremble.|It was my crumbs, he said. I brought the mouse out into the open.
Agnes did not tell him he was wrong to care.|She said, the owl is hungry too. Winter is long for everyone.
But we have not finished reading, said Thomas.|Sometimes the last word is not where you think it is.
He knelt down and counted the wing marks.|There were two wings. There were claw scratches. But there was not one drop, and not one hair.
Then Biscuit began to sniff, a little way beyond the last print.|Under the edge of a tuft of grass was a hole no wider than a thumb.
Did the mouse get away? whispered Eli.|Listen, said Thomas. They all held their breath.
Somewhere under their feet came a very small scratching.|The mouse was alive.
It had dived into the snow just as the owl struck.|Down there is a whole hidden town.
All winter, mice and voles dig tunnels between the snow and the ground.|They have bedrooms, pantries, and long roads that no one above can see.
But is it not freezing? asked Eli.|Snow is full of trapped air, said Thomas. And air is very good at keeping warmth in.
On a bitter night, it can be far warmer under the snow than above it.|The cold white blanket is really a blanket.
Eli looked at the snow on his glove.|Each tiny flake had six sides.
That is because of the way water holds hands when it freezes.|Its smallest parts link together in rings of six.
Eli wanted to leave more crumbs.|Seeds are better than cake, said Agnes. And we will put them close to the hedge, where there is cover.
So they made a little table under the thickest branches.|Biscuit was told it was not for him. He was not pleased.
That night, Eli watched the hedge until his eyes grew heavy.|A round shape sat on the gatepost, and turned its head almost all the way round to look at him.
Good night, said Eli to the owl. I hope you find your supper somewhere else.|The owl blinked, spread its wings, and made no sound at all.
In the morning, there was a brand new line of prints.|Two long ones in front, and two small ones behind.
The front prints are made by the back feet, said Thomas. It jumps right over its own hands.|Now, detective. Who came to dinner?"""
L=[l.split('|') for l in T.split('\n')]
json.dump(L,open('lines.json','w'))
print(len(L),sum(len(x.split()) for l in L for x in l))
