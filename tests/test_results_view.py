
"""Automated tests for the Streamlit assessment results presentation."""

import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from src.app.results_view import render_assessment_results


class TestAssessmentResultsView(unittest.TestCase):
    """Verify that assessment results are presented safely."""

    def setUp(self):
        self.verification = SimpleNamespace(
            verification_passed=True,
            stored_score=0.75,
            reconstructed_score=0.75,
            absolute_difference=0.0,
            tolerance=1e-5,
        )

        self.explanation = {
            "susceptibility": {
                "stored_score": 0.75,
                "reconstructed_score": 0.75,
                "absolute_difference": 0.0,
                "verification_tolerance": 1e-5,
            },
            "location": {
                "row": 100,
                "column": 200,
                "x": 250000.0,
                "y": 9850000.0,
                "crs": "EPSG:32737",
            },
            "contribution_ranking": [
                {
                    "rank": 1,
                    "label": "Distance to rivers",
                    "factor_score": 0.8,
                    "ahp_weight": 0.435,
                    "weighted_contribution": 0.348,
                    "factor_type": "physical-susceptibility indicator",
                },
                {
                    "rank": 2,
                    "label": "Elevation",
                    "factor_score": 0.7,
                    "ahp_weight": 0.187,
                    "weighted_contribution": 0.131,
                    "factor_type": "physical-susceptibility indicator",
                },
            ],
            "interpretation": {
                "overall": "This is a synthetic verified interpretation.",
                "population_exposure_note": (
                    "Population represents an exposure-related indicator."
                ),
            },
            "limitations": [
                "The index is not a calibrated flood probability.",
                "The assessment is not a real-time flood forecast.",
            ],
        }

        self.workflow_result = {
            "selection": object(),
            "evidence": object(),
            "contributions": object(),
            "verification": self.verification,
            "explanation": self.explanation,
        }

    def _patch_streamlit(self):
        """Mock the Streamlit display functions used by the results view."""

        return [
            patch("src.app.results_view.st.error"),
            patch("src.app.results_view.st.write"),
            patch("src.app.results_view.st.warning"),
            patch("src.app.results_view.st.success"),
            patch("src.app.results_view.st.markdown"),
            patch("src.app.results_view.st.metric"),
            patch("src.app.results_view.st.caption"),
            patch("src.app.results_view.st.info"),
            patch("src.app.results_view.st.dataframe"),
            patch(
                "src.app.results_view.st.columns",
                return_value=[MagicMock(), MagicMock()],
            ),
        ]

    def test_non_dictionary_result_is_rejected(self):
        with patch(
            "src.app.results_view.st.error"
        ) as error:
            render_assessment_results(None)

        error.assert_called_once_with(
            "Assessment results have an unexpected structure."
        )

    def test_incomplete_result_is_rejected(self):
        incomplete_result = {
            "selection": object(),
            "verification": self.verification,
        }

        with patch(
            "src.app.results_view.st.error"
        ) as error:
            render_assessment_results(incomplete_result)

        error.assert_called_once_with(
            "Assessment results are incomplete."
        )

    def test_failed_score_verification_withholds_normal_results(self):
        self.verification.verification_passed = False

        patches = self._patch_streamlit()

        with patches[0] as error, \
             patches[1] as write, \
             patches[2] as warning, \
             patches[3] as success, \
             patches[5] as metric, \
             patches[8] as dataframe:

            render_assessment_results(self.workflow_result)

        error.assert_any_call(
            "Score verification failed. A verified susceptibility interpretation is withheld."
        )

        warning.assert_called_once()

        self.assertGreaterEqual(write.call_count, 4)

        success.assert_not_called()
        metric.assert_not_called()
        dataframe.assert_not_called()

    def test_verified_result_displays_score_and_location(self):
        patches = self._patch_streamlit()

        with patches[1] as write, \
             patches[3] as success, \
             patches[5] as metric, \
             patches[6] as caption:

            render_assessment_results(self.workflow_result)

        success.assert_called_once_with(
            "Assessment completed. Score verification passed."
        )

        metric.assert_any_call(
            "Relative susceptibility index",
            "0.750000",
        )

        metric.assert_any_call(
            "Reconstructed score",
            "0.75000000",
        )

        metric.assert_any_call(
            "Absolute difference",
            "0.0000000000",
        )

        displayed_text = " ".join(
            str(call.args)
            for call in write.call_args_list
        )

        self.assertIn("row 100", displayed_text)
        self.assertIn("column 200", displayed_text)
        self.assertIn("250000.000", displayed_text)
        self.assertIn("9850000.000", displayed_text)
        self.assertIn("EPSG:32737", displayed_text)

        caption.assert_any_call(
            "This is a relative MCDA susceptibility index, "
            "not a calibrated flood probability."
        )

    def test_verified_result_displays_factor_contributions(self):
        patches = self._patch_streamlit()

        with patches[8] as dataframe:
            render_assessment_results(self.workflow_result)

        dataframe.assert_called_once()

        displayed_rows = dataframe.call_args.args[0]

        self.assertEqual(len(displayed_rows), 2)

        self.assertEqual(
            displayed_rows[0]["Factor"],
            "Distance to rivers",
        )

        self.assertEqual(
            displayed_rows[0]["Factor role"],
            "physical-susceptibility indicator",
        )

    def test_verified_result_displays_interpretation_and_limitations(self):
        patches = self._patch_streamlit()

        with patches[6] as caption, \
             patches[7] as info, \
             patches[4] as markdown, \
             patches[1] as write:

            render_assessment_results(self.workflow_result)

        write.assert_any_call(
            "This is a synthetic verified interpretation."
        )

        info.assert_called_once_with(
            "Population represents an exposure-related indicator."
        )

        displayed_markdown = " ".join(
            str(call.args)
            for call in markdown.call_args_list
        )

        self.assertIn(
            "Model limitations",
            displayed_markdown,
        )

        self.assertIn(
            "not a calibrated flood probability",
            displayed_markdown,
        )

        self.assertIn(
            "not a real-time flood forecast",
            displayed_markdown,
        )

    def test_verified_result_without_ranking_skips_factor_table(self):
        self.explanation["contribution_ranking"] = None

        patches = self._patch_streamlit()

        with patches[8] as dataframe, \
             patches[3] as success:

            render_assessment_results(self.workflow_result)

        success.assert_called_once()
        dataframe.assert_not_called()


if __name__ == "__main__":
    unittest.main()
