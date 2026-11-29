using Microsoft.EntityFrameworkCore.Migrations;

#nullable disable

namespace Backend.Migrations
{
    /// <inheritdoc />
    public partial class AddKeyDetection : Migration
    {
        /// <inheritdoc />
        protected override void Up(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.AddColumn<string>(
                name: "Key",
                table: "Analyses",
                type: "TEXT",
                nullable: true);

            migrationBuilder.AddColumn<double>(
                name: "KeyConfidence",
                table: "Analyses",
                type: "REAL",
                nullable: true);

            migrationBuilder.AddColumn<string>(
                name: "KeyMode",
                table: "Analyses",
                type: "TEXT",
                nullable: true);
        }

        /// <inheritdoc />
        protected override void Down(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.DropColumn(
                name: "Key",
                table: "Analyses");

            migrationBuilder.DropColumn(
                name: "KeyConfidence",
                table: "Analyses");

            migrationBuilder.DropColumn(
                name: "KeyMode",
                table: "Analyses");
        }
    }
}
