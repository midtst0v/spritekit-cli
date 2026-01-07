# SpriteKit
<p align="center">
  <img src="logo.svg" width="50%">
</p>

**SpriteKit** is a command line tool for automating the creation of sprite sheets. I originally developed this as a final for a first semester programming course in college, which was itself a rehash of an old, shoddy Perl script I wrote to solve the same problem.

# Requirements
- **python >= 3.14**
- **wand >= 0.6.12**

**Wand** requires **ImageMagick**. Installation instructions for your platform of choice can be found [in Wand's docs](https://docs.wand-py.org/en/0.6.12/guide/install.html).

# API Info
SpriteKit is the culmination of two classes: the **Animation** and the **Sheet**, both of which inherit from Wand's **Image** class; any methods you can call on an Image can also be called on Animations and Sheets, but it's **probably not** in your best interest to call these methods on Animations.

Animations always end up within a Sheet at the end of the processing chain. This means any Image methods called on a Sheet are applied to the Animations added into it. Thus, processing an Animation before adding it to a sheet may lead to potentially unwanted results.

**TL;DR:** If you want to call **Image** methods on either of these classes, call them on the **Sheet** and **always do it last**. Alternatively, you may `clone` the respective Animation/Sheet instance down to an Image, sacrificing the abstractions SpriteKit provides in return.