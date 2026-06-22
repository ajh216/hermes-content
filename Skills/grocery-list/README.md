### Usage:
This skill is useful for planning a grocery shopping list for quick and easy to prepare meals during the week. It also thoughtfully lays out its list in a way the reflects the logical organization of western grocery stores. 

I haven't extensively tested it in stand-alone, no context invocation. I find that it excels pretty well with the following kinds of requests:
```
/grocery-list I need help putting together a grocery list for next week. Can you pick out 4 dinner recipes for me and put together a grocery list? It's summertime so I'd prefer to use fruits and vegetables that are in season. I'd like two meals to feature chicken as the main protein. Also, there should only be AT MOST ONE meal which is pasta, noodle, or heavily carb-based. 
```

### Sources:
This skill and its companion helper script are specifically designed to work with America's Test Kitchen (I am a paying subscriber, my intent is not to defraud them). The approach should be adaptable to any recipe site you might like - it's the script that does the difficult work of deterministically extracting the ingredients. A little time with developer options in your browser and it should be easy enough to replicate for other sites. 

#### Caveats:
I haven't been able to perfect it to spit out every ingredient with perfection - **it does occasionally miss or skip things.**

Be sure to use the URLs provided in its output and verify that it got everything; otherwise you might be making a second trip.