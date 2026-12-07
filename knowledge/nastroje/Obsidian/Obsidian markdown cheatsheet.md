 obsidian markdown cheetsheet

```
# Heading 1
```

## Heading 2

```
## Heading 2
```

**Heading up to six**

```
# This is a heading 1
## This is a heading 2
### This is a heading 3
#### This is a heading 4
...
```

**Bold**

```
**text**
```

**==Highlight==**

```
==this text is highlighted==
```

~~Strikethrough~~

```
~~this text is crossed out~~
```

`Grey Highlight`

```
`Highlight`
```

**`Grey Highlight Bold`**

```
**`Grey Highlight Bold`**
```

```

**Named URL Link**  
[Google UK](https://google.co.uk/)

```

[Google UK](https://google.co.uk/)

```

**Line Break**

---

```
---
```

**Bullet**

- Bullet Point 1
- Bullet Point 2

```
- Bullet 
```

**Checklist**

- [x] Checklist unticked
- [ ] Checklist ticked

```
- [ ] list 
- [x] list 

**`Code Blocks`**

````
Put 3 (```) signs before and after the code.

```
<code>

```

````

**`Code Blocks - Code Language`**

```
Put 3 (```) signs before with the language name then and (```) after the code.
```

# Obsidian Links

#### Link to other document in vault.

Right click `Add Link` start typing the name of the other document.

[ORBNET Systems Products](https://publish.obsidian.md/orbnetsys/ORBNET+Systems+Products)

[Same link different text](https://publish.obsidian.md/orbnetsys/ORBNET+Systems+Products)

```
[[ORBNET Systems Products]]

[[ORBNET Systems Products|Same link different text]]
```

#### Link to headings in same document

Right click `Add Link` then start with `#` then start typing the name of the other heading you want to link to.

[Heading 1](https://publish.obsidian.md/orbnetsys/z_template/Obsidian+Cheat+Sheet#Heading%201)

[Heading 1 is the link](https://publish.obsidian.md/orbnetsys/z_template/Obsidian+Cheat+Sheet#Heading%201)

```
[[#Heading 1]]

[[#Heading 1|Heading 1 is the link]]
```

```

**Blockquotes**

> Blockquotes
> 
> > Blockquotes Block
> > 
> > > Blockquotes Block Block

> ```
>  Blockquote Tab
> ```
> 
> > ```
> >  Blockquotes Block Tab
> > ```
> > 
> > > ```
> > >  Blockquotes Block Block Tab
> > > ```

```
> Blockquotes
>> Blockquotes
>>> Block Block

> 	 Blockquote Tab
>> 	 Blockquotes Block Tab
>>> 	 Blockquotes Block Block Tab
```

**Quote**

```
 Quote
	Quote Tab
		Quote Tab
```

```
	 Quote
		Quote Tab
			Quote Tab
```

**Callouts**

```
> [!info] 
> Here's a callout block. 
> It supports **Markdown**, [[Internal link|Wikilinks]], and [[Embed files|embeds]]!
> 
> ![[z_img/ce9088d7c8331f747aaba60bb28d6735_MD5.jpg|135]]
```

Info

Here's a callout block.  
It supports **Markdown**, [Wikilinks](https://publish.obsidian.md/orbnetsys/Internal+link), and [embeds](https://publish.obsidian.md/orbnetsys/Embed+files)!

![z_img/ce9088d7c8331f747aaba60bb28d6735_MD5.jpg](https://publish-01.obsidian.md/access/615884bcd1dd55256cf8c0cb3ac4af38/z_img/ce9088d7c8331f747aaba60bb28d6735_MD5.jpg)

```
> [!tip] Callouts can have custom titles
> Like this one.
```

Callouts can have custom titles

Like this one.

```
> [!faq]- Are callouts foldable? > Yes! In a foldable callout, the contents are hidden when the callout is collapsed.

// Use `-` to default closed, use `+` to default open.
```

Are callouts foldable?

Are callouts foldable?

Yes! In a foldable callout, the contents are hidden when the callout is collapsed.

> **Callout types**

Info

Tip

Warning

Todo

Example

Abstract

Question

Success

Quote

Failure

Danger

Bug

https://help.obsidian.md/callouts#Customize+callouts

# Tables

Right click `Insert` > `Table`

|Table Cell A|Table Cell B|
|---|---|
|A|B|

```

| Table Cell A | Table Cell B |
| ------------ | ------------ |
| A            | B            |

```

Table with images.

|Table Cell A|Table Cell B|
|---|---|
|![z_img/7204fc7d6cced938b154dbacb8c013e7_MD5.jpeg](https://publish-01.obsidian.md/access/615884bcd1dd55256cf8c0cb3ac4af38/z_img/7204fc7d6cced938b154dbacb8c013e7_MD5.jpeg)|![z_img/ce9088d7c8331f747aaba60bb28d6735_MD5.jpg](https://publish-01.obsidian.md/access/615884bcd1dd55256cf8c0cb3ac4af38/z_img/ce9088d7c8331f747aaba60bb28d6735_MD5.jpg)|

```

| Table Cell A                                              | Table Cell B                                             |
| --------------------------------------------------------- | -------------------------------------------------------- |
| ![[z_img/7204fc7d6cced938b154dbacb8c013e7_MD5.jpeg\|140]] | ![[z_img/ce9088d7c8331f747aaba60bb28d6735_MD5.jpg\|135]] |

```

# Emojis

Emojis are valid, in Windows press [Windows] + [.] from the icon menu select the icon you want to use.

😀😁😂🤣😃😄😅😆😉😊😋😎 👈👉☝️🫵👆👇✌️🤞🫰🖖🫱🫲 ▶️⏸️⏯️⏹️⏺️⏭️⏮️⏩⏪◀️🔼⏫

# Images

```
![[z_img/ce9088d7c8331f747aaba60bb28d6735_MD5.jpg]]
![[z_img/ce9088d7c8331f747aaba60bb28d6735_MD5.jpg|175]]
![[z_img/ce9088d7c8331f747aaba60bb28d6735_MD5.jpg|135]]

#### Link content from another note into a document

This adds the note document into the current document. The page title is shown and the note is displayed behind a Blockquote

```
![[ORBNET Systems Products]]
```

![z_img/257f69a94f1d75b16e510b8e02b7d2cf_MD5.jpg](https://publish-01.obsidian.md/access/615884bcd1dd55256cf8c0cb3ac4af38/z_img/257f69a94f1d75b16e510b8e02b7d2cf_MD5.jpg)