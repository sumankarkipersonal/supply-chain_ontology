CQ1	Which suppliers does company X depend on, and what type of dependency is each (manufacturing, component, single-source, geographic)?	SPARQL
CQ2	Which companies depend on supplier Y?	Inverse property, SPARQL
CQ3*	Which dependencies are single-source, and which companies carry them?	SPARQL
CQ4	Which companies are indirectly dependent on supplier Z through an intermediate supplier (second-tier)?	Property chain, HermiT
CQ5	Which portfolios are exposed to an event at supplier Y?	Property chain: portfolio holds a position in an equity, the issuer depends on Y, and the event affects Y
CQ6	Which positions in portfolio P are exposed to more than one event or more than one supplier?	SPARQL with aggregation (OWL can’t count)
CQ7*	Which companies share a common supplier, so a single event hits several holdings at once?	SPARQL, or a defined class
CQ8 For each dependency, which filing, section and passage supports it, and when was it filed?	SPARQL over the reified SupplyRelation
CQ9*	Which dependencies are supported by more than one passage ?	SPARQL
CQ10	Which extracted relations name a supplier that doesn’t appear in the evidence passage (hallucinated)?	SHACL
CQ11	Which extracted relations have a reversed direction, or an entity of the wrong type (for example a product used as a supplier)?	SHACL, plus HermiT with disjointness
CQ12	How many extracted relations were correct, reversed, hallucinated or over-read, per company and overall?	SPARQL against the gold standard
CQ13: “In which countries are the suppliers located, and how many dependencies does each country account for?”