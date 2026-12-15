
"""Automated tests for the application assessment service."""

import unittest
from unittest.mock import patch

import numpy as np

from src.app.assessment_service import assess_validated_location


class TestAssessmentService(unittest.TestCase):
    """Verify safe handoff from spatial validation to the interpreter."""

    def setUp(self):
        self.validation_result = {
            "valid": True,
            "status": "valid",
            "row": 4,
            "column": 7,
        }

    def test_non_dictionary_validation_result_is_rejected(self):
        with self.assertRaises(TypeError):
            assess_validated_location(None)

    def test_unsuccessful_spatial_validation_is_rejected(self):
        invalid_result = {
            "valid": False,
            "status": "outside_boundary",
            "row": 4,
            "column": 7,
        }

        with patch(
            "src.app.assessment_service.load_cached_model_inputs"
        ) as loader:
            with self.assertRaises(ValueError):
                assess_validated_location(invalid_result)

            loader.assert_not_called()

    def test_missing_valid_flag_is_rejected(self):
        invalid_result = {
            "status": "valid",
            "row": 4,
            "column": 7,
        }

        with self.assertRaises(ValueError):
            assess_validated_location(invalid_result)

    def test_inconsistent_validation_status_is_rejected(self):
        invalid_result = {
            "valid": True,
            "status": "nodata",
            "row": 4,
            "column": 7,
        }

        with patch(
            "src.app.assessment_service.load_cached_model_inputs"
        ) as loader:
            with self.assertRaises(ValueError):
                assess_validated_location(invalid_result)

            loader.assert_not_called()

    def test_missing_row_is_rejected(self):
        invalid_result = {
            "valid": True,
            "status": "valid",
            "column": 7,
        }

        with self.assertRaises(TypeError):
            assess_validated_location(invalid_result)

    def test_missing_column_is_rejected(self):
        invalid_result = {
            "valid": True,
            "status": "valid",
            "row": 4,
        }

        with self.assertRaises(TypeError):
            assess_validated_location(invalid_result)

    def test_non_integer_indices_are_rejected(self):
        invalid_cases = [
            ("row", 4.5),
            ("column", 7.5),
            ("row", "4"),
            ("column", "7"),
            ("row", None),
            ("column", None),
        ]

        for field, value in invalid_cases:
            with self.subTest(field=field, value=value):
                invalid_result = self.validation_result.copy()
                invalid_result[field] = value

                with self.assertRaises(TypeError):
                    assess_validated_location(invalid_result)

    def test_boolean_indices_are_rejected(self):
        invalid_cases = [
            ("row", True),
            ("row", False),
            ("column", True),
            ("column", False),
        ]

        for field, value in invalid_cases:
            with self.subTest(field=field, value=value):
                invalid_result = self.validation_result.copy()
                invalid_result[field] = value

                with self.assertRaises(TypeError):
                    assess_validated_location(invalid_result)

    def test_negative_indices_are_rejected(self):
        invalid_cases = [
            ("row", -1),
            ("column", -1),
        ]

        for field, value in invalid_cases:
            with self.subTest(field=field, value=value):
                invalid_result = self.validation_result.copy()
                invalid_result[field] = value

                with self.assertRaises(ValueError):
                    assess_validated_location(invalid_result)

    def test_valid_numpy_integer_indices_are_accepted(self):
        validation_result = {
            "valid": True,
            "status": "valid",
            "row": np.int64(4),
            "column": np.int64(7),
        }

        model_inputs = object()
        workflow_result = {"assessment": "successful"}

        with patch(
            "src.app.assessment_service.load_cached_model_inputs",
            return_value=model_inputs,
        ) as loader:
            with patch(
                "src.app.assessment_service.run_interpreter_workflow",
                return_value=workflow_result,
            ) as workflow:

                result = assess_validated_location(
                    validation_result
                )

        self.assertIs(result, workflow_result)
        loader.assert_called_once_with()
        workflow.assert_called_once_with(
            model_inputs,
            4,
            7,
        )

    def test_valid_assessment_loads_inputs_and_calls_interpreter(self):
        model_inputs = object()
        workflow_result = {
            "selection": "selected",
            "verification": "passed",
        }

        with patch(
            "src.app.assessment_service.load_cached_model_inputs",
            return_value=model_inputs,
        ) as loader:
            with patch(
                "src.app.assessment_service.run_interpreter_workflow",
                return_value=workflow_result,
            ) as workflow:

                result = assess_validated_location(
                    self.validation_result
                )

        self.assertEqual(result, workflow_result)
        loader.assert_called_once_with()
        workflow.assert_called_once_with(
            model_inputs,
            4,
            7,
        )

    def test_model_loading_failure_is_propagated(self):
        with patch(
            "src.app.assessment_service.load_cached_model_inputs",
            side_effect=RuntimeError("Model loading failed"),
        ) as loader:
            with patch(
                "src.app.assessment_service.run_interpreter_workflow"
            ) as workflow:

                with self.assertRaisesRegex(
                    RuntimeError,
                    "Model loading failed",
                ):
                    assess_validated_location(
                        self.validation_result
                    )

                loader.assert_called_once_with()
                workflow.assert_not_called()

    def test_interpreter_failure_is_propagated(self):
        model_inputs = object()

        with patch(
            "src.app.assessment_service.load_cached_model_inputs",
            return_value=model_inputs,
        ):
            with patch(
                "src.app.assessment_service.run_interpreter_workflow",
                side_effect=RuntimeError("Interpreter failed"),
            ) as workflow:

                with self.assertRaisesRegex(
                    RuntimeError,
                    "Interpreter failed",
                ):
                    assess_validated_location(
                        self.validation_result
                    )

                workflow.assert_called_once_with(
                    model_inputs,
                    4,
                    7,
                )


if __name__ == "__main__":
    unittest.main()
