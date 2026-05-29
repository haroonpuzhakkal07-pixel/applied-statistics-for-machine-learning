from scipy.stats import (
    ttest_ind,
    chi2_contingency,
    f_oneway
)


def perform_ttest(group1, group2):

    statistic, p_value = ttest_ind(
        group1,
        group2
    )

    return statistic, p_value



def perform_chi_square(table):

    statistic, p_value, dof, expected = chi2_contingency(
        table
    )

    return statistic, p_value



def perform_anova(*groups):

    statistic, p_value = f_oneway(
        *groups
    )

    return statistic, p_value



def interpret_result(p_value, alpha=0.05):

    if p_value < alpha:
        return "Reject Null Hypothesis"

    else:
        return "Fail to Reject Null Hypothesis"