Feature: Map a diagram into a learning schema and measure it
  The learner draws a diagram in draw.io. The mapper stores what it can map,
  ignores the rest, and answers yes/no questions about the stored schema.
  Needs: 1.1.2.2, 1.1.2.5, 1.1.2.6, 1.1.2.7 (see specs/needs.md)

  Scenario: The import shows everything that was drawn
    # Criteria 1.1.2.7.1 and 1.1.2.7.2
    When I import the diagram "complete-schema.drawio"
    Then the import succeeds
    And the printed schema contains exactly:
      | kind         | name or text                        | details  |
      | concept      | Tokenizer                           |          |
      | concept      | Token                               |          |
      | concept      | Token ID                            |          |
      | relationship | Tokenizer -> Token                  | produces |
      | relationship | Token -> Token ID                   | maps-to  |
      | question     | Why do LLMs prefer sub-word tokens? | Token    |

  Scenario: The schema survives a separate run
    # Criterion 1.1.2.6.1
    Given I imported the diagram "complete-schema.drawio"
    When I ask the metric questions in a separate run
    Then the answer to "schema-stored" is "yes"

  Scenario: A loose arrow is ignored and the rest is imported
    # Criterion 1.1.2.6.2
    When I import the diagram "loose-arrow.drawio"
    Then the import succeeds
    And the printed schema contains exactly:
      | kind         | name or text         | details |
      | concept      | Rain                 |         |
      | concept      | Wet ground           |         |
      | relationship | Rain -> Wet ground   | causes  |

  Scenario: The metric answers match a diagram with known gaps
    # Metrics in specs/application-metrics.md; needs 1.1.2.2 and 1.1.2.5
    Given I imported the diagram "schema-with-gaps.drawio"
    When I ask the metric questions in a separate run
    Then the answers are exactly:
      | metric              | answer | items              |
      | concepts-connected  | no     | Attention          |
      | concepts-defined    | no     | Token              |
      | relationships-named | no     | Token -> Embedding |
      | questions-present   | no     |                    |
      | schema-stored       | yes    |                    |
