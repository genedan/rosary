"""
Main Rosary class.
"""

from prayers import (
    APOSTLES_CREED,
    GLORY_BE,
    HAIL_HOLY_QUEEN,
    HAIL_MARY,
    OH_MY_JESUS,
    OUR_FATHER,
    PRAYER_TO_ST_JOSEPH,
    ROSARY_PRAYER,
    SIGN_OF_THE_CROSS
)

from utilities import pray

class Rosary:
    """
    Main class for defining the structure of Rosary, as well as calling the prayers during its recitation.

    Parameters
    ----------

    mysteries: dict
         A dict specifying which Mystery will go along with your Rosary. Joyful, Sorrowful, Glorious, or Luminous.
    scriptures: list
         A list of length 5 of scriptures to be read during each decade. One element per decade.
    st_joseph: bool,
         A bool specifying whether St. Joseph's prayer will be recited towards the end of the Rosary.
    """

    def __init__(
            self,
            mysteries: dict,
            scriptures: list,
            st_joseph: bool
    ):
        self.mysteries = mysteries
        self.scriptures = scriptures
        self.st_joseph = st_joseph

    def recite(self) -> None:
        """
        Recitation of the Rosary
        """
        # Make the Sign of the Cross.
        pray(prayer=SIGN_OF_THE_CROSS)

        # Hold the Crucifix, say the Apostle's Creed.
        pray(prayer=APOSTLES_CREED)

        # On the first bead, say Our Father.
        pray(prayer=OUR_FATHER)

        # Say one Hail Mary on each of the next three beads:
        for bead in range(3):
            pray(prayer=HAIL_MARY)

        # Say the Glory Be.
        pray(prayer=GLORY_BE)

        # Five decades.
        for decade in range(5):
            self.decade(nth=decade)

        # After saying the five decades, say the Hail, Holy Queen,
        # Followed by the Rosary Prayer.
        pray(prayer=HAIL_HOLY_QUEEN)
        pray(prayer=ROSARY_PRAYER)

        # Optional prayer to St. Joseph.
        if self.st_joseph:
            pray(prayer=PRAYER_TO_ST_JOSEPH)

        # Conclude with the Sign of the Cross.
        pray(prayer=SIGN_OF_THE_CROSS)

    def decade(self, nth: int) -> None:
        """
            Recitation of an individual decade.
        """
        pray(prayer=self.mysteries[nth])
        pray(prayer=self.scriptures[nth])

        # Ten beads of each decade
        for bead in range(10):
            pray(prayer=HAIL_MARY)

        # Say Glory Be.
        pray(prayer=GLORY_BE)

        # Say O my Jesus
        pray(prayer=OH_MY_JESUS)